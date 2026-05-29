
import os, shutil
from lib.s3_lib import upload_to_aws
from config import root_path

from config import BASE_DIR
import base64

def get_base64_image(module: str = '', file_name: str = '', full_path=False):
    # Validate file_name
    if not file_name:
        print("File name is empty. Using placeholder image.")
        return ""

    # Construct file path
    file_path = file_name if full_path else f"{module}/{file_name}"
    absolute_path = os.path.join(BASE_DIR, "static/images", file_path)

    # Ensure file_path is not a directory
    if os.path.isdir(absolute_path):
        print(f"Path is a directory, not a file: {absolute_path}. Using placeholder image.")
        return ""

    try:
        # Open and encode the image
        with open(absolute_path, "rb") as image_file:
            encoded_image = base64.b64encode(image_file.read()).decode("utf-8")
    except FileNotFoundError:
        print(f"Image file not found: {absolute_path}. Using placeholder image.")
        return ""
    except Exception as e:
        print(f"Unexpected error: {e}. Using placeholder image.")
        return ""

    return encoded_image

def get_placeholder_image():
    placeholder_path = os.path.join(BASE_DIR, "static/images/default/logo.png")
    try:
        with open(placeholder_path, "rb") as placeholder_file:
            return base64.b64encode(placeholder_file.read()).decode("utf-8")
    except FileNotFoundError:
        print(f"Placeholder image not found: {placeholder_path}.")
        return ""  # Return empty string or a fallback value

# Helper function to convert font to base64 if it exists
def font_to_base64(font_path):
    if os.path.exists(font_path):
        with open(font_path, "rb") as font_file:
            return base64.b64encode(font_file.read()).decode("utf-8")
    else:
        print(f"Warning: Font file not found - {font_path}")
        return None

def upload_file(file, path, file_name='', args={}):
    upload_path = root_path + '/static/uploads/%s'%( '%s/'%path if path else '')
    return save_file(file, upload_path, 'images/%s'%path, file_name)
    

def upload_image_file(file, path, file_name='', is_private=False, args={}, file_extension=''):
    if is_private:
        upload_path = root_path + '/uploads/%s'%( '%s/'%path if path else '')
    else:
        upload_path = root_path + '/static/images/%s'%( '%s/'%path if path else '')
        
    return save_file(file, upload_path, 'images/%s'%path, file_name, args, file_extension)


def save_file(file, upload_path, path, file_name='', args={}, file_extension=''):
    file_name = file_name if file_name else file.filename
    
    if not os.path.exists(upload_path):
        os.makedirs(upload_path)
        
    with open("%s%s"%(upload_path, file_name), "wb") as buffer:

        if file_extension == 'zip':
            shutil.copyfileobj(file, buffer)
        else:
            shutil.copyfileobj(file.file, buffer)
    
    if os.getenv('FILE_STORAGE') == 'S3':
        upload_to_aws("%s%s"%(upload_path, file_name), '%s%s'%('%s/'%path if path else '', file_name), args)
        os.remove("%s%s"%(upload_path, file_name))
        
    return file_name
    
def move_file_to_s3(file, path, file_name, args={}):
    # file: /home/project/static/images/image_name.ext
    # path: images/company (path on s3)
    # name: image_name.ext (name on s3)
    
    if os.getenv('FILE_STORAGE') == 'S3':
        upload_to_aws(file, '%s%s'%('%s/'%path if path else '', file_name), args)
        os.remove(file)
        
    return file_name
