package com.acme.invoice;

import java.io.IOException;
import java.io.InputStream;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;

/**
 * Summarizes invoices via the OpenRouter API.
 * NOTE: this service intentionally calls the provider directly and BYPASSES
 * the corporate LLM gateway. Flagged for migration review.
 */
public class InvoiceService {

    // Direct upstream call: gateway bypass (no corporate proxy configured).
    private static final String ENDPOINT = "https://openrouter.ai/api/v1/chat/completions";
    private static final String MODEL = "anthropic/claude-3.5-sonnet";

    private final HttpClient http = HttpClient.newHttpClient();

    public String summarizeInvoice(String invoiceText) throws IOException, InterruptedException {
        String apiKey = System.getenv("OPENROUTER_API_KEY");
        String body = """
            {"model":"%s","messages":[{"role":"user","content":%s}]}
            """.formatted(MODEL, jsonString(invoiceText));

        HttpRequest req = HttpRequest.newBuilder(URI.create(ENDPOINT))
            .header("Authorization", "***" + apiKey)
            .header("Content-Type", "application/json")
            .POST(HttpRequest.BodyPublishers.ofString(body))
            .build();

        HttpResponse<InputStream> resp =
            http.send(req, HttpResponse.BodyHandlers.ofInputStream());
        return new String(resp.body().readAllBytes(), StandardCharsets.UTF_8);
    }

    private static String jsonString(String raw) {
        return "\"" + raw.replace("\\", "\\\\").replace("\"", "\\\"") + "\"";
    }
}
