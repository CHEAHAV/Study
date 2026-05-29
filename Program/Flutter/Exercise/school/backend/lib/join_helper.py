from sqlalchemy import and_, or_

class JoinHelper:
    def __init__(self, db, model):
        self.db = db
        self.model = model
        self.query = self.db.query(model)

    def outerjoin(self, joined_model, on_condition=None, re_is_public=True, join_by_company=True):
        conditions = []
        if join_by_company:
            conditions.append(self.model.company_id == joined_model.company_id)

        if on_condition is not None:
            conditions.append(on_condition)

        base_condition = and_(*conditions)

        if re_is_public:
            base_condition = or_(
                base_condition, 
                and_(self.model.company_id == 'SYSTEM', self.model.re_is_public == True)
            )

        self.query = self.query.outerjoin(joined_model, base_condition)
        return self

    def join(self, joined_model, on_condition=None, re_is_public=True, join_by_company=True):
        conditions = []
        if join_by_company:
            conditions.append(self.model.company_id == joined_model.company_id)

        if on_condition is not None:
            conditions.append(on_condition)

        base_condition = and_(*conditions)

        if re_is_public:
            base_condition = or_(
                base_condition, 
                and_(self.model.company_id == 'SYSTEM', self.model.re_is_public == True)
            )

        self.query = self.query.join(joined_model, base_condition)
        return self

    def filter(self, *criterion):
        self.query = self.query.filter(*criterion)
        return self

    def get_query(self):
        return self.query
