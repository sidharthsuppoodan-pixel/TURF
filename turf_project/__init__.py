import pymysql
from django.db.backends.base.base import BaseDatabaseWrapper
from django.db.backends.mysql.features import DatabaseFeatures

pymysql.install_as_MySQLdb()

# Bypass version check for older MariaDB
BaseDatabaseWrapper.check_database_version_supported = lambda self: None

# Disable RETURNING syntax (not supported in MariaDB < 10.5)
DatabaseFeatures.can_return_columns_from_insert = property(lambda self: False)
DatabaseFeatures.can_return_rows_from_bulk_insert = property(lambda self: False)
