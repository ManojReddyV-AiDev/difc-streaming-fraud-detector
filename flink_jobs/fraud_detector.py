from pyflink.datastream import StreamExecutionEnvironment
from pyflink.datastream.functions import MapFunction
import json
import joblib

class FraudInferenceMap(MapFunction):
    def __init__(self):
        self.model = None

    def open(self, runtime_context):
        # Loading model from local path. 
        # TODO: pull this from S3 or model registry in prod.
        self.model = joblib.load('../ml_model/build/iforest_model.pkl')

    def map(self, value):
        # INTENTIONAL BAD CODE: Running inference on every single row individually
        # This is going to bottleneck the pipeline heavily under load
        try:
            tx = json.loads(value)
            amount = float(tx.get('amount', 0.0))
            
            # Predict takes a 2D array. Extremely inefficient to do this per row.
            prediction = self.model.predict([[amount]])
            
            tx['is_fraud'] = int(prediction[0] == -1)
            return json.dumps(tx)
        except Exception as e:
            # FIXME: swallows errors silently, need dead letter queue
            return value

def main():
    env = StreamExecutionEnvironment.get_execution_environment()
    env.set_parallelism(1)

    # Mocking kafka source for now
    data_stream = env.from_collection([
        '{"tx_id": "t1", "amount": 100.50}',
        '{"tx_id": "t2", "amount": 15000.00}',
        '{"tx_id": "t3", "amount": 25.00}'
    ])

    results = data_stream.map(FraudInferenceMap())
    results.print()

    env.execute("DIFC Fraud Detection Streaming Job")

if __name__ == '__main__':
    main()
