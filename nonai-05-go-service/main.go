package main

import (
	"log"
	"net/http"

	"acme.dev/nonai-05-go-service/internal/handler"
)

func main() {
	mux := http.NewServeMux()
	h := &handler.Health{}
	mux.HandleFunc("/healthz", h.Handle)
	log.Println("nonai-05-go-service listening on :8080")
	log.Fatal(http.ListenAndServe(":8080", mux))
}
