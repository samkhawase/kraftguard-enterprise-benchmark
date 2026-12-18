// Ticket triager: routes inbound support tickets through a LiteLLM proxy
// using claude-3-5-sonnet to assign priority and team.
package main

import (
	"bytes"
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"os"
)

const model = "claude-3-5-sonnet"

type triageRequest struct {
	Model    string    `json:"model"`
	Messages []message `json:"messages"`
}

type message struct {
	Role    string `json:"role"`
	Content string `json:"content"`
}

func litellmURL() string {
	base := os.Getenv("LITELLM_BASE_URL")
	if base == "" {
		base = "http://litellm-proxy.internal:4000"
	}
	return base + "/v1/chat/completions"
}

func triage(ticket string) (string, error) {
	payload := triageRequest{
		Model: model,
		Messages: []message{
			{Role: "system", Content: "Classify the ticket as p1/p2/p3 and pick a team."},
			{Role: "user", Content: ticket},
		},
	}
	body, _ := json.Marshal(payload)
	req, err := http.NewRequest(http.MethodPost, litellmURL(), bytes.NewReader(body))
	if err != nil {
		return "", err
	}
	req.Header.Set("Authorization", "Bearer "+os.Getenv("LITELLM_API_KEY"))
	req.Header.Set("Content-Type", "application/json")

	resp, err := http.DefaultClient.Do(req)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	out, err := io.ReadAll(resp.Body)
	if err != nil {
		return "", err
	}
	var parsed map[string]any
	if err := json.Unmarshal(out, &parsed); err != nil {
		return "", fmt.Errorf("bad litellm response: %w", err)
	}
	return string(out), nil
}

func main() {
	result, err := triage("Customer cannot login since this morning, outage suspected.")
	if err != nil {
		fmt.Fprintln(os.Stderr, "triage failed:", err)
		os.Exit(1)
	}
	fmt.Println(result)
}
