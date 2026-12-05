
package com.tamilselvan.lungcancersystem.service;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.core.io.ByteArrayResource;
import org.springframework.http.HttpEntity;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.stereotype.Service;
import org.springframework.util.LinkedMultiValueMap;
import org.springframework.util.MultiValueMap;
import org.springframework.web.client.RestClient;

import java.util.Map;

@Service
public class CtPredictionService {

    private final RestClient restClient;

    public CtPredictionService(
            @Value("${python.api.url:http://127.0.0.1:5000}")
            String apiUrl) {

        this.restClient = RestClient.create(apiUrl);
    }

    public Map<String, Object> predict(
            byte[] imageBytes,
            String filename,
            String contentType) {

        ByteArrayResource imageResource =
                new ByteArrayResource(imageBytes) {
                    @Override
                    public String getFilename() {
                        return filename;
                    }
                };

        HttpHeaders imageHeaders = new HttpHeaders();

        imageHeaders.setContentType(
                MediaType.parseMediaType(contentType)
        );

        HttpEntity<ByteArrayResource> imagePart =
                new HttpEntity<>(imageResource, imageHeaders);

        MultiValueMap<String, Object> body =
                new LinkedMultiValueMap<>();

        body.add("image", imagePart);

        return restClient.post()
                .uri("/api/ct/predict")
                .contentType(MediaType.MULTIPART_FORM_DATA)
                .body(body)
                .retrieve()
                .body(Map.class);
    }
}
