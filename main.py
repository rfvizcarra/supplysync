from fastapi import (
    FastAPI,
    Depends,
    Form,
    Request,
    Response,
    Cookie,
    HTTPException,
    status,
)
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy.orm import Session
from database import engine, SessionLocal
import utils
import models
import json
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from datetime import timedelta
import uvicorn

models.Base.metadata.create_all(bind=engine)

app = FastAPI()
app.mount("/pages/static", StaticFiles(directory="pages/static"), name="static")
templates = Jinja2Templates(directory="pages")

# Global Categories list to ensure consistency across all pages
CATEGORIES = ["Food", "Clothing", "Hygiene", "Bedding", "Water"]


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def load_organizations():
    try:
        with open("organizations.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []


@app.get("/")
@app.get("/login", response_class=HTMLResponse)
def get_auth_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})


@app.post("/login")
async def login(
    response: Response,
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    user = db.query(models.User).filter(models.User.username == username).first()
    if user:  # Add password check here in production
        response = RedirectResponse(url="/dashboard", status_code=303)
        response.set_cookie(key="active_user", value=username)
        return response
    return RedirectResponse(url="/login?error=invalid", status_code=303)


@app.get("/logout")
async def logout():
    response = RedirectResponse(url="/login", status_code=303)
    response.delete_cookie("active_user")
    return response


@app.get("/register", response_class=HTMLResponse)
def get_registration_page():
    # Just read and return the file exactly as it is
    with open("pages/register.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/register")
async def register(
    response: Response,
    username: str = Form(...),
    password: str = Form(...),
    organization: str = Form(...),
    db: Session = Depends(get_db),
):
    existing_user = (
        db.query(models.User).filter(models.User.username == username).first()
    )
    if existing_user:
        return RedirectResponse(url="/register?error=exists", status_code=303)

    new_user = models.User(
        username=username, hashed_password=password, organization=organization
    )
    db.add(new_user)
    db.commit()

    response = RedirectResponse(url="/dashboard", status_code=303)
    response.set_cookie(key="active_user", value=username)
    return response


@app.get("/dashboard", response_class=HTMLResponse)
def get_dashboard_page(
    request: Request, db: Session = Depends(get_db), active_user: str = Cookie(None)
):
    if not active_user:
        return RedirectResponse(url="/login", status_code=303)

    current_user = (
        db.query(models.User).filter(models.User.username == active_user).first()
    )
    users = db.query(models.User).all()
    statuses = db.query(models.SupplyStatus).all()

    status_map = {(s.org_name, s.category): s.status_level for s in statuses}
    # -3 hour timezone adjustment
    time_map = {
        (s.org_name, s.category): (s.last_updated - timedelta(hours=3)).strftime(
            "%d/%m %H:%M"
        )
        for s in statuses
        if s.last_updated
    }

    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "users": users,
            "status_map": status_map,
            "time_map": time_map,
            "categories": CATEGORIES,
            "username": current_user.username if current_user else "Guest",
            "organization": current_user.organization if current_user else "None",
        },
    )


@app.get("/setup", response_class=HTMLResponse)
def get_setup_page(
    request: Request, db: Session = Depends(get_db), active_user: str = Cookie(None)
):
    user = db.query(models.User).filter(models.User.username == active_user).first()
    if not user:
        return RedirectResponse(url="/login", status_code=303)

    statuses = (
        db.query(models.SupplyStatus)
        .filter(models.SupplyStatus.org_name == active_user)
        .all()
    )
    current_map = {s.category: s.status_level for s in statuses}

    return templates.TemplateResponse(
        "setup.html",
        {
            "request": request,
            "username": user.username,
            "organization": user.organization,
            "categories": CATEGORIES,
            "current_map": current_map,
        },
    )


@app.post("/update_status")
async def update_status(
    request: Request, db: Session = Depends(get_db), active_user: str = Cookie(None)
):
    if not active_user:
        return RedirectResponse(url="/login", status_code=303)

    form_data = await request.form()
    for category, level in form_data.items():
        existing_status = (
            db.query(models.SupplyStatus)
            .filter(
                models.SupplyStatus.org_name == active_user,
                models.SupplyStatus.category == category,
            )
            .first()
        )

        if existing_status:
            existing_status.status_level = level
        else:
            db.add(
                models.SupplyStatus(
                    org_name=active_user, category=category, status_level=level
                )
            )

    db.commit()
    return RedirectResponse(url="/dashboard", status_code=303)


@app.get("/public", response_class=HTMLResponse)
def get_public_view(request: Request, db: Session = Depends(get_db)):
    users = db.query(models.User).all()
    statuses = db.query(models.SupplyStatus).all()
    status_map = {(s.org_name, s.category): s.status_level for s in statuses}
    time_map = {
        (s.org_name, s.category): (s.last_updated - timedelta(hours=3)).strftime(
            "%d/%m %H:%M"
        )
        for s in statuses
        if s.last_updated
    }

    return templates.TemplateResponse(
        "public.html",
        {
            "request": request,
            "users": users,
            "status_map": status_map,
            "time_map": time_map,
            "categories": CATEGORIES,
        },
    )


@app.get("/organization/{org_name}", response_class=HTMLResponse)
async def get_org_details(request: Request, org_name: str):
    all_orgs = load_organizations()
    org_info = next(
        (o for o in all_orgs if o["name"].strip() == org_name.strip()), None
    )

    if not org_info:
        return HTMLResponse(content="Organization info not found", status_code=404)

    return templates.TemplateResponse(
        "org_details.html", {"request": request, "org": org_info}
    )


if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8080)
