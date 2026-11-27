import cloudinary
import cloudinary.uploader

from app.config import get_settings


def upload_file(file_object):
    settings = configure_cloudinary()
    return cloudinary.uploader.upload(file_object, folder=settings.cloudinary_folder)


def delete_file(public_id: str, resource_type: str) -> dict:
    configure_cloudinary()
    return cloudinary.uploader.destroy(public_id, resource_type=resource_type)


def configure_cloudinary():
    settings = get_settings()
    if not all((settings.cloudinary_cloud_name, settings.cloudinary_api_key, settings.cloudinary_api_secret)):
        raise RuntimeError("Cloudinary credentials are not configured")

    cloudinary.config(
        cloud_name=settings.cloudinary_cloud_name,
        api_key=settings.cloudinary_api_key,
        api_secret=settings.cloudinary_api_secret,
        secure=True,
    )
