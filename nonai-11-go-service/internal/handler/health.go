package handler

import (
	"fmt"
	"net/http"
)

// Health answers liveness probes for the nonai-11-go-service service.
type Health struct{}

func (h *Health) Handle(w http.ResponseWriter, _ *http.Request) {
	w.Header().Set("Content-Type", "application/json")
	fmt.Fprintln(w, `{"service":"nonai-11-go-service","status":"ok"}`)
}
