
package com.tamilselvan.lungcancersystem.service;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestClient;

import java.util.Map;

@Service
public class PredictionService {

    private final RestClient restClient;

    public PredictionService(
            @Value("${python.api.url:http://127.0.0.1:5000}")
            String apiUrl) {

        this.restClient = RestClient.create(apiUrl);
    }

    public Map<String, Object> predict(
            Map<String, Object> surveyData) {

        return restClient.post()
                .uri("/api/predict")
                .body(surveyData)
                .retrieve()
                .body(Map.class);
    }
}
