
package com.tamilselvan.lungcancersystem.controller;

import com.tamilselvan.lungcancersystem.service.CtPredictionService;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.util.Map;

@RestController
@RequestMapping("/api/ct")
public class CtPredictionController {

    private final CtPredictionService ctPredictionService;

    public CtPredictionController(
            CtPredictionService ctPredictionService) {

        this.ctPredictionService = ctPredictionService;
    }

    @PostMapping(
        value = "/predict",
        consumes = "multipart/form-data"
    )
    public ResponseEntity<?> predict(
            @RequestParam("image") MultipartFile image) {

        try {

            if (image.isEmpty()) {
                return ResponseEntity.badRequest().body(
                        Map.of(
                                "status", "error",
                                "message", "Please upload a CT image."
                        )
                );
            }

            String contentType = image.getContentType();

            if (contentType == null ||
                    !contentType.startsWith("image/")) {

                return ResponseEntity.badRequest().body(
                        Map.of(
                                "status", "error",
                                "message", "Please upload a valid image."
                        )
                );
            }

            Map<String, Object> result =
                    ctPredictionService.predict(
                            image.getBytes(),
                            image.getOriginalFilename(),
                            contentType
                    );

            return ResponseEntity.ok(result);

        } catch (org.springframework.web.client.RestClientResponseException e) {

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
                            "message", "Python prediction service is unavailable."
                    )
            );

        } catch (Exception e) {

            return ResponseEntity.internalServerError().body(
                    Map.of(
                            "status", "error",
                            "message", "Unable to process the uploaded image."
                    )
            );
        }
    }
}
