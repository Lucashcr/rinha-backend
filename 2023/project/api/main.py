from contextlib import asynccontextmanager
from http import HTTPStatus
from uuid import UUID

from fastapi import Depends, FastAPI, Request, Response
from fastapi.exceptions import HTTPException, RequestValidationError
from fastapi.responses import JSONResponse, PlainTextResponse

from api.database.mongo import PersonRepository
from api.models.person import CreatePersonModel, PersonListModel, PersonModel


@asynccontextmanager
async def lifespan(app: FastAPI):
    await PersonRepository.create_indexes()
    yield


app = FastAPI(title="Rinha de Backend 2023", lifespan=lifespan)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = exc.errors()

    is_type_error = False
    for err in errors:
        err_type = err.get("type", "")
        is_type_error = err_type.endswith("_type") or err_type in ["missing"]
        if is_type_error:
            break

    status_code = 400 if is_type_error else 422

    return JSONResponse(
        status_code=status_code,
        content={"detail": errors},
    )


@app.get("/")
async def health():
    return {"status": "ok"}


@app.post(
    "/pessoas",
    status_code=HTTPStatus.CREATED,
    response_model=PersonModel,
)
async def create_person(
    payload: CreatePersonModel,
    response: Response,
    repository: PersonRepository = Depends(PersonRepository),
):
    if not payload.stack:
        payload.stack = []

    result, error = await repository.create(**payload.model_dump())

    if not result:
        raise HTTPException(status_code=422, detail=error)

    response.headers["Location"] = f"/pessoas/{result['id']}"
    return PersonModel.model_validate(result, by_name=True)


@app.get("/pessoas/{id}", response_model=PersonModel)
async def get_person_by_id(
    id: UUID,
    repository: PersonRepository = Depends(PersonRepository),
):
    result = await repository.get_by_id(id)
    if not result:
        raise HTTPException(status_code=404, detail="Person not found")

    return PersonModel.model_validate(result, by_name=True)


@app.get("/pessoas", response_model=PersonListModel)
async def list_people(
    t: str,
    repository: PersonRepository = Depends(PersonRepository),
):
    result = await repository.filter_by_term(t)
    return PersonListModel.model_validate(result, by_name=True)


@app.get("/contagem-pessoas", response_class=PlainTextResponse)
async def count_people(repository: PersonRepository = Depends(PersonRepository)) -> str:
    result = await repository.count()
    return str(result)
