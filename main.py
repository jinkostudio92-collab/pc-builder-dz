@app.get("/components")
async def get_components(category: str, white_only: bool = False, db: Session = Depends(get_db)):
    query = db.query(Component).filter(Component.category == category)
    if white_only:
        query = query.filter(Component.color == "White")
    return query.all()