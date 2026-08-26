@dag(dag_id="process_sales")
def process_sales():
    # Decorate parse_file as a task
    @task
    def parse_file(inputfile: str, outputfile: str):
        with open(inputfile) as infile:
            data = json.load(infile)
            with open(outputfile, "w") as outfile:
                json.dump(data, outfile)

    pull_file("http://dataserver/sales.json", "latestsales.json")
    # Call the parse_file task
    parse_file("latestsales.json", "latestsales_parsed.json")


process_sales()
