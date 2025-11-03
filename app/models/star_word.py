from sqlalchemy.ext.automap import automap_base
from app.database import engine


Base = automap_base()
Base.prepare(autoload_with=engine)
StarWord = Base.classes.starword