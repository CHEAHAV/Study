
from typing import Annotated
from fastapi import Depends, HTTPException
from core.security import User, get_current_active_user
from .db import db
import core.lib as core_lib
from datetime import datetime
import time, uuid
from main import app
___ = core_lib.getLang

class CRUD_COMMENT:
  
  
  def approve_reject_comment(self, obj, comment, current_user):

    cm = list(obj.comment) if obj.comment else []
    cm.append({
      'id': str(uuid.uuid4()),
      'user_id': str(current_user.id),
      'datetime': str(datetime.now()),
      'comment': comment
    })

    return cm

  def post_comment(self, id, comment,current_user):
    obj = self.db.query(self.model).filter(self.model.id == id).first()
    if obj:
      cm = list(obj.comment)

      if not cm:
        cm = []

      id = str(uuid.uuid4())
      cm.append({
        'id': id,
        'datetime': str(datetime.now()),
        'comment': comment
      })

      obj.comment = cm
      self.db.add(obj)
      self.db.commit()

      return {'message': 'Record was save successfully', 'id': id}

    else:
      raise HTTPException(status_code=404, detail=core_lib.getLang("record_not_found", lang=current_user.language))

  def get_all_comments(self, id: str, current_user: Annotated[User, Depends(get_current_active_user)]):
    obj = self.db.query(self.model).filter(self.model.id == id).first()
    if obj:
      cm = list(obj.comment)
      return cm if cm else []

    else:
      raise HTTPException(status_code=404, detail=core_lib.getLang("record_not_found", lang=current_user.language))

  def get_comment(self, id: str, comment_id: str, current_user: Annotated[User, Depends(get_current_active_user)]):
    obj = self.db.query(self.model).filter(self.model.id == id).first()
    if obj:
      cm = list(obj.comment)

      if not cm:
        return {'message': 'Comment not found'}

      for c in cm:
        if c['id'] == comment_id:
          return c

      return {'message': 'Comment not found'}

    else:
      raise HTTPException(status_code=404, detail=core_lib.getLang("record_not_found", lang=current_user.language))

  def update_comment(self, id, comment_id, comment, current_user):
    obj = self.db.query(self.model).filter(self.model.id == id).first()
    if obj:
      cm = list(obj.comment)

      if not cm:
        return {'message': 'Comment not found'}

      for k, c in enumerate(cm):
        if c['id'] == comment_id:
          prev_cm = c['prev_cm'] if 'prev_cm' in c else []

          if prev_cm:
            prev_cm.append({'datetime': c['updated_at'], 'comment': c['comment']})

          else:
            prev_cm.append({'datetime': c['datetime'], 'comment': c['comment']})

          cm[k] = {
            'id': c['id'],
            'datetime': c['datetime'],
            'updated_at': str(datetime.now()),
            'comment': comment,
            'prev_cm': prev_cm
          }
          obj.comment = cm
          self.db.add(obj)
          self.db.commit()
          return {'message': 'Comment was updated successfully'}

      return {'message': 'Comment not found'}

    else:
      raise HTTPException(status_code=404, detail=core_lib.getLang("record_not_found", lang=current_user.language))

  def delete_comment(self, id, comment_id, current_user: Annotated[User, Depends(get_current_active_user)]):
    obj = self.db.query(self.model).filter(self.model.id == id).first()
    if obj:
      cm = list(obj.comment)

      if not cm:
        return {'message': 'Comment not found'}

      for k, c in enumerate(cm):
        if c['id'] == comment_id:
          del cm[k]
          obj.comment = cm
          self.db.add(obj)
          self.db.commit()
          return {'message': 'Comment was deleted successfully'}

      return {'message': 'Comment not found'}

    else:
      raise HTTPException(status_code=404, detail=core_lib.getLang("record_not_found", lang=current_user.language))
