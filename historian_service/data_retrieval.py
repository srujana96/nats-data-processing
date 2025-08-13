import graphene
from graphql.utilities import print_schema
from influxdb_client import InfluxDBClient

MY_INFLUXDB_TOKEN = "GnfK3CtIlnXODzNRThGaSe75aPHORiQaPtBE4i2oGQDFDOp1kVOJd7qbX9XxkW2Ua-3KcWZtkPkDEp30MavGWg=="

client = InfluxDBClient(url="http://localhost:8086", token=MY_INFLUXDB_TOKEN, org="acme_corp")
query_api = client.query_api()

class SensorData(graphene.ObjectType):
    time = graphene.String()
    temperature = graphene.Float()
    humidity = graphene.Float()
    energy_usage = graphene.Float()

class Query(graphene.ObjectType):
    sensordata = graphene.List(SensorData,
            start=graphene.String(required=False),
            stop=graphene.String(required=False),
            max_energy=graphene.Float(required=False) )
    
    def resolve_sensordata(self, info, start=None, stop=None, max_energy=None):
        start = start or "-5h"
        stop = stop or "now()"

        query = f'''\
        from(bucket: "the_bucket")\
        |> range(start: {start}, stop:{stop})\
        |> filter(fn: (r) => r._measurement == "sensor_data")\
        |> filter(fn: (r) => r._field == "energy_usage" or r._field == "humidity" or r._field == "temperature")'''
        condition = []
        if max_energy is not None: 
            condition.append(f'r._value >= {max_energy}')
        
            query += f'''
            |> filter(fn: (r) => r._field == "energy_usage" and {''.join(condition)})
            '''
        result = query_api.query(org="acme_corp", query=query)
        data_list = {}
        for table in result:
            for record in table.records:
                # combine using time 
                ts = record.get_time().isoformat()
                if(ts not in data_list.keys()):
                    data_list[ts] = { "time": ts, "temperature": 0, "humidity": 0, "energy_usage": 0 }
                    
                data_list[ts][record.get_field()] = record.get_value()    

        #iterate data_list
        return [SensorData( time= data_list[each_item]["time"] ,temperature= data_list[each_item]["temperature"], humidity= data_list[each_item]["humidity"], energy_usage= data_list[each_item]["energy_usage"] ) for each_item in data_list.keys()]
 
# --- GraphQL Execution ---
schema = graphene.Schema(query=Query, auto_camelcase=False)

query_string = '''
{
  sensordata (max_energy: 400.0){
    time 
    energy_usage
  }
}
'''
result = schema.execute(query_string)

#(start: "2024-06-01T00:00:00Z", stop: "2024-06-02T00:00:00Z")
#(max_enery: 450.0)
# --- Print Output ---
if result.errors:
    print("Errors:", result.errors)
else:
    res = result.data["sensordata"]
    for each_data in res:
        print(each_data)
        #print(f"Temperature: {each_data['temperature']}")
#sdl = print_schema (schema.graphql_schema)
#print(sdl)     