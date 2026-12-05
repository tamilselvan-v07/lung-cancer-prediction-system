
package com.tamilselvan.lungcancersystem.controller;

import com.tamilselvan.lungcancersystem.service.PredictionService;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
@RequestMapping("/api/survey")
public class PredictionController {

    private final PredictionService predictionService;

    public PredictionController(PredictionService predictionService) {
        this.predictionService = predictionService;
    }

    @PostMapping("/predict")
    public ResponseEntity<?> predict(
            @RequestBody Map<String, Object> surveyData) {

        try {

            Map<String, Object> result =
                    predictionService.predict(surveyData);

            return ResponseEntity.ok(result);

        } catch (org.springframework.web.client.RestClientResponseException e) {

    System.out.println("PYTHON API ERROR:");
    System.out.println(e.getResponseBodyAsString());

    return ResponseEntity.status(e.getStatusCode()).body(
            Map.of(
                    "status", "error",
                    "message", e.getResponseBodyAsString()
            )
    );

        } catch (org.springframework.web.client.RestClientException e) {

            return ResponseEntity.status(503).body(
                    Map.of(
                            "status", "error",
                            "message", "Python prediction service is unavailable"
                    )
            );
        }
    }
}
