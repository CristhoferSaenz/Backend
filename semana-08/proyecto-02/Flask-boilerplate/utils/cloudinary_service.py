import os
import cloudinary
import cloudinary.uploader


def _configure():
    cloudinary.config(
        cloud_name=os.getenv("CLOUDINARY_CLOUD_NAME"),
        api_key=os.getenv("CLOUDINARY_API_KEY"),
        api_secret=os.getenv("CLOUDINARY_API_SECRET"),
        secure=True,
    )


def upload_routine_image(file_storage, folder="gym_api/routines"):
    _configure()
    res = cloudinary.uploader.upload(file_storage, folder=folder, resource_type="image")
    return {
        "image_url": res.get("secure_url"),
        "image_public_id": res.get("public_id"),
    }


def delete_routine_image(public_id: str | None):
    if not public_id:
        return
    _configure()
    cloudinary.uploader.destroy(public_id, resource_type="image")