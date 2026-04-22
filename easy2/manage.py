from flask_migrate import Migrate
from eeazycrm.config import DevelopmentConfig, TestConfig, ProductionConfig

import os
from eeazycrm import create_app, db

app = create_app()
migrate = Migrate(app, db)

if __name__ == '__main__':
    # Flask-Script is deprecated, using standard app.run or flask CLI is preferred.
    # For now, making it runnable as a simple script.
    app.run()


