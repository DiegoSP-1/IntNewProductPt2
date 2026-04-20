from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
class Config(BaseSettings):
    #PRUEBA1="hola"
   #prueba1:str = Field(default="Hola",alias="PRUEBA1")
    #prueba2:int = Field(default=123,alias="PRUEBA2")
    supabase_url:str = Field(default="", alias="SUPABASE_URL")
    supabase_key:str = Field(default="", alias="SUPABASE_KEY")
    supabase_schema:str = Field(default="", alias="SUPABASE_SCHEMA")
    supabase_table:str = Field(default="", alias="SUPABASE_TABLE")    
    allowed_origins:list[str] = Field(default=[],alias="ALLOWED_ORIGINS")

    model_config = SettingsConfigDict(
        env_file=os.path.join(BASE_DIR, ".env"),
        env_file_encoding="utf-8",
        extra="ignore" #el valor por default es: forbid
    )

config = Config()
#print(config.prueba1)
#print(config.prueba2)
print(">>>", repr(config.supabase_url))

print("URL:", repr(config.supabase_url))
print("KEY:", repr(config.supabase_key))
print(config.allowed_origins)
