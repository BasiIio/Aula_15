from sqlalchemy import create_engine
import pandas as pd


host = 'localhost'
user = 'root'
password = ''
database = 'bd_mod2_aula04'

query = 'SELECT produto * ´preço unitario` FROM cadastro_produtos '

engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

df_produtos = pd.read_sql('cadastro_produtos', engine)
print(df_produtos)