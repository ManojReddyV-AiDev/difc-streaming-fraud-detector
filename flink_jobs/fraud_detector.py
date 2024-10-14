from pyflink.datastream import StreamExecutionEnvironment
from pyflink.datastream.functions import FlatMapFunction
import json
import joblib

class FraudInferenceMicroBatch(FlatMapFunction):
    def __init__(self, batch_size=100):
        self.model = None
        self.batch_size = batch_size
        self.buffer = []

    def open(self, runtime_context):
        self.model = joblib.load('../ml_model/build/iforest_model.pkl')

    def flat_map(self, value):
        self.buffer.append(value)
        
        # FIX: micro-batching inference to resolve kafka backpressure
        if len(self.buffer) >= self.batch_size:
            parsed_txs = []
            features = []
            
            for raw_tx in self.buffer:
                try:
                    tx = json.loads(raw_tx)
                    parsed_txs.append(tx)
                    features.append([float(tx.get('amount', 0.0))])
                except:
                    pass
            
            if features:
                predictions = self.model.predict(features)
                for i, tx in enumerate(parsed_txs):
                    tx['is_fraud'] = int(predictions[i] == -1)
                    yield json.dumps(tx)
                    
            self.buffer = []

def main():
    env = StreamExecutionEnvironment.get_execution_environment()
    env.set_parallelism(4) # bumped parallelism

    data_stream = env.from_collection([
        '{"tx_id": "t1", "amount": 100.50}',
        '{"tx_id": "t2", "amount": 15000.00}',
        '{"tx_id": "t3", "amount": 25.00}'
    ])

    results = data_stream.flat_map(FraudInferenceMicroBatch(batch_size=2))
    results.print()

    env.execute("DIFC Fraud Detection Streaming Job")

if __name__ == '__main__':
    main()
