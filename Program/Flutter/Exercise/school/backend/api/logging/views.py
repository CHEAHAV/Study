from fastapi import Depends, HTTPException
from core.security import User, get_current_active_user
from main import app
from lib.render_api import response_data
import os
from fastapi.responses  import JSONResponse,FileResponse, StreamingResponse
from config import BASE_DIR
from typing import List
from datetime import datetime
import re
import json

@app.get("/api/v1/wb/get-list-logging-file", tags=['Logging'])
async def get_list_logging_file(
  lang: str = 'kh',
  page: int = 1,
  page_size: int = 10,
  current_user: User = Depends(get_current_active_user),
  search: str = '',
):
  try:
    files = []
    log_dirs = ['app', 'eod', 'portal']
    for log_type in log_dirs:
      dir_path = os.path.join(BASE_DIR, 'log', log_type)
      if os.path.isdir(dir_path):
        files_in_dir = os.listdir(dir_path)
        files.extend(files_in_dir)

    files: List[str] = sorted(files)

    def extract_date_from_filename(fname):
      # Try to find an 8-digit date in the filename
      match = re.search(r'(\d{8})', fname)
      if match:
        try:
          dt = datetime.strptime(match.group(1), "%Y%m%d")
          return dt.strftime("%Y-%m-%d")
        except Exception:
          pass
      return None

    # Apply search filters
    if search:
      search = json.loads(search) if isinstance(search, str) else search
      filtered_files = []
      for fname in files:
        file_date = extract_date_from_filename(fname)
        for f in search:
          if (file_date and f["value"] in file_date) or (f["value"] in fname):
            filtered_files.append(fname)
    else:
      filtered_files = files
    total_files = len(filtered_files)
    start = (page - 1) * page_size
    end = start + page_size
    if end > total_files:
      end = total_files
    paginated_files = filtered_files[start:end]

    paginated_files = [
      {
        "filename": fname,
        "date": extract_date_from_filename(fname)
      }
      for fname in paginated_files
    ]
    response = {
      "ok": True,
      "status": 200,
      "title": "AppSetting",
      "message": "Data was retrieved successfully",
      "error": {},
      "data": {
      "lists": paginated_files,
      "summary": [],
      "meta_data": {
        "total": total_files,
        "total_page": (total_files + page_size - 1) // page_size,
        "current_page": page,
        "size": page_size
      }
      },
      "redirect_url": "",
      "request_id": ""
    }
    return JSONResponse(response, status_code=200)

  except Exception as e:
    raise HTTPException(status_code=500, detail=str(e))

def log_file_streamer(file_path: str, chunk_size: int = 1024):
    with open(file_path, 'r') as file:
        while True:
            data = file.read(chunk_size)
            if not data:
                break
            yield data
            
@app.get("/api/v1/wb/view-logging-file", tags=['Logging'],response_class=FileResponse)
async def view_logging_file(file_name:str, lang: str = 'kh', current_user: User = Depends(get_current_active_user)):
  try:
    log_dirs = ['app', 'eod', 'portal']
    for log_type in log_dirs:
        log_file_path = os.path.join(BASE_DIR, 'log', log_type, file_name)
        if os.path.exists(log_file_path):
          return StreamingResponse(log_file_streamer(log_file_path), media_type="text/plain")
    raise HTTPException(status_code=404, detail="Log file not found")
  except Exception as e:
      raise HTTPException(status_code=500, detail=str(e))

  # try:
    # return open(BASE_DIR+'/log/'+file_name,'r').read()
    # print(BASE_DIR+'/log/'+file_name)
    # return FileResponse(BASE_DIR+'/log/'+file_name)

  # except Exception as e:
  #   raise e


