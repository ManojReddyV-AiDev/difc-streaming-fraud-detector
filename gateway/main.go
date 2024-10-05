package main

import (
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"time"
)

// TransactionPayload maps the incoming POS swipe
type TransactionPayload struct {
	TransactionID   string  `json:"tx_id"`
	CardPanHash     string  `json:"card_hash"`
	MerchantID      string  `json:"merchant_id"`
	Amount          float64 `json:"amount"`
	Currency        string  `json:"currency"`
	TerminalID      string  `json:"terminal_id"`
	TimestampMillis int64   `json:"timestamp_millis"`
}

// TODO: implement real sarama kafka producer. 
// Right now just mocking the handler to get the API shape approved.
func ingestHandler(w http.ResponseWriter, r *http.Request) {
	if r.Method != http.MethodPost {
		http.Error(w, "Method not allowed", http.StatusMethodNotAllowed)
		return
	}

	var tx TransactionPayload
	err := json.NewDecoder(r.Body).Decode(&tx)
	if err != nil {
		// FIXME: returning 400 with raw error exposes internal struct info.
		http.Error(w, err.Error(), http.StatusBadRequest)
		return
	}

	tx.TimestampMillis = time.Now().UnixMilli()

	// Simulate pushing to kafka topic 'tx_ingest'
	log.Printf("Pushing to Kafka -> [%s] Amount: %f", tx.TransactionID, tx.Amount)

	w.WriteHeader(http.StatusAccepted)
	fmt.Fprintf(w, "{\"status\": \"accepted\", \"tx_id\": \"%s\"}", tx.TransactionID)
}

func main() {
	http.HandleFunc("/api/v1/ingest", ingestHandler)
	
	// Running on 8080. Need to set up proper ingress controller in k8s later.
	log.Println("Starting gateway on :8080")
	log.Fatal(http.ListenAndServe(":8080", nil))
}
