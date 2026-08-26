from supabase import Client, create_client

from app.core.config import settings


supabase: Client = create_client(
    settings.SUPABASE_URL,
    settings.SUPABASE_SERVICE_ROLE_KEY,
)

storage_client = supabase.storage.from_(
    settings.SUPABASE_BUCKET,
)