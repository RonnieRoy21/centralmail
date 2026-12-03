from fastapi import FastAPI, HTTPException, status
from email_model import EmailModel
from email_service import send_otp_email

from starlette.middleware.cors import CORSMiddleware

app = FastAPI(title="CentralMailAPI")

app.add_middleware(
    CORSMiddleware,
    allow_headers=["*"],
    allow_methods=["POST"],
    allow_origins=["https://digifarm-sb35.onrender.com"],
    allow_credentials=False,
)


@app.post("/sendmail")
async def sendEmail(email: EmailModel):
    try:
        response = await send_otp_email(email=email)
        return response
    except Exception as e:
        raise HTTPException(
            detail=e.args, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
