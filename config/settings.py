"""Configurações da aplicação."""
import os
from typing import Optional

from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Classe para gerenciar configurações da aplicação."""

    # MySQL
    MYSQL_HOST: str = os.getenv("MYSQL_HOST", "localhost")
    MYSQL_PORT: int = int(os.getenv("MYSQL_PORT", "3306"))
    MYSQL_USER: str = os.getenv("MYSQL_USER", "root")
    MYSQL_PASSWORD: str = os.getenv("MYSQL_PASSWORD", "")
    MYSQL_DATABASE: str = os.getenv("MYSQL_DATABASE", "seguros_db")
    MYSQL_TEST_DATABASE: str = os.getenv("MYSQL_TEST_DATABASE", "seguros_test_db")

    # MongoDB
    MONGODB_HOST: str = os.getenv("MONGODB_HOST", "localhost")
    MONGODB_PORT: int = int(os.getenv("MONGODB_PORT", "27017"))
    MONGODB_USER: Optional[str] = os.getenv("MONGODB_USER")
    MONGODB_PASSWORD: Optional[str] = os.getenv("MONGODB_PASSWORD")
    MONGODB_DATABASE: str = os.getenv("MONGODB_DATABASE", "seguros_logs")
    MONGODB_TEST_DATABASE: str = os.getenv("MONGODB_TEST_DATABASE", "seguros_logs_test")
    MONGODB_AUTH_SOURCE: str = os.getenv("MONGODB_AUTH_SOURCE", "admin")

    # App
    APP_ENV: str = os.getenv("APP_ENV", "development")
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

    @classmethod
    def get_mysql_connection_string(cls, use_test_db: bool = False) -> dict:
        """Retorna configuração de conexão MySQL."""
        return {
            "host": cls.MYSQL_HOST,
            "port": cls.MYSQL_PORT,
            "user": cls.MYSQL_USER,
            "password": cls.MYSQL_PASSWORD,
            "database": cls.MYSQL_TEST_DATABASE if use_test_db else cls.MYSQL_DATABASE,
        }

    @classmethod
    def get_mongodb_connection_string(cls, use_test_db: bool = False) -> str:
        """Retorna string de conexão MongoDB."""
        if cls.MONGODB_USER and cls.MONGODB_PASSWORD:
            auth = f"{cls.MONGODB_USER}:{cls.MONGODB_PASSWORD}@"
        else:
            auth = ""

        db_name = cls.MONGODB_TEST_DATABASE if use_test_db else cls.MONGODB_DATABASE

        return f"mongodb://{auth}{cls.MONGODB_HOST}:{cls.MONGODB_PORT}/{db_name}"


settings = Settings()