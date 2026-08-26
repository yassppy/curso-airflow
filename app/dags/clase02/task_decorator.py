# Import the task decorator
from airflow.sdk import task

@dag(dag_id='file_update')
def file_update():
  # Decorate the function as a task
  @task
  def pull_file(URL, savepath):
    r = requests.get(URL)
    with open(savepath, 'wb') as f:
      f.write(r.content)
    print(f"File pulled from {URL} and saved to {savepath}")
  # Call the task
  pull_file('http://dataserver/sales.json', 'latestsales.json')

file_update()
