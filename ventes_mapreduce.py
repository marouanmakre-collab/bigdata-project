from mrjob.job import MRJob
import csv
from datetime import datetime

class MRAggregationVentes(MRJob):

    def mapper(self, _, line):
        row = list(csv.reader([line]))[0]

        try:
            # ignorer l'entête
            if row[0] == "Row ID":
                return

            order_date = row[2]
            region = row[12]
            category = row[14]
            sales = float(row[17])

            # convertir la date en période (année-mois)
            date_obj = datetime.strptime(order_date, "%m/%d/%Y")
            period = date_obj.strftime("%Y-%m")

            yield ("Category", category), sales
            yield ("Region", region), sales
            yield ("Period", period), sales

        except:
            pass

    def reducer(self, key, values):
        yield key, sum(values)

if __name__ == '__main__':
    MRAggregationVentes.run()