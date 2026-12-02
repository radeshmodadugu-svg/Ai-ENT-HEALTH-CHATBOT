
import os

from dotenv import load_dotenv
from supabase import create_client, Client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SECRET_KEY = os.getenv("SUPABASE_SECRET_KEY")

if not SUPABASE_URL or not SUPABASE_SECRET_KEY:
    raise RuntimeError(
        "Missing SUPABASE_URL or SUPABASE_SECRET_KEY in .env"
    )

supabase: Client = create_client(
    SUPABASE_URL,
    SUPABASE_SECRET_KEY
)

def test_database_connection():
    result = (
        supabase.table("chat_history")
        .select("id")
        .limit(1)
        .execute()
    )
    return result.data

def save_chat_turn(
    session_id,
    user_id,
    user_message,
    bot_response,
    language,
    prediction=None,
    confidence=None,
    symptoms=None,
    followup_question=None,
    explanation=None,
    guidance=None,
):
    return (
        supabase.table("chat_history")
        .insert({
            "session_id": session_id,
            "user_id": user_id,
            "user_message": user_message,
            "bot_response": bot_response,
            "language": language,
            "prediction": prediction,
            "confidence": confidence,
            "symptoms": symptoms or [],
            "followup_question": followup_question,
            "explanation": explanation,
            "guidance": guidance,
        })
        .execute()
    )


def save_prediction(session_id, predicted_disease, confidence, model_version=None):
    return (
        supabase.table("prediction_logs")
        .insert({
            "session_id": session_id,
            "predicted_disease": predicted_disease,
            "confidence": confidence,
            "model_version": model_version,
        })
        .execute()
    )