// MainActivity.java
package com.example.solartracker;

import android.os.Bundle;
import android.view.MotionEvent;
import android.view.View;
import android.widget.Button;
import android.widget.CompoundButton;
import android.widget.Switch;
import android.widget.Toast;

import androidx.appcompat.app.AppCompatActivity;

import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

public class MainActivity extends AppCompatActivity {

    private boolean isAutoMode = true;
    private final String esp32Ip = "http://192.168.1.13";
    private final ExecutorService executor = Executors.newSingleThreadExecutor();

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        Switch modeToggle = findViewById(R.id.mode_toggle);
        Button btnUp = findViewById(R.id.btn_up);
        Button btnDown = findViewById(R.id.btn_down);
        Button btnLeft = findViewById(R.id.btn_left);
        Button btnRight = findViewById(R.id.btn_right);

        View[] arrowButtons = {btnUp, btnDown, btnLeft, btnRight};

        modeToggle.setChecked(isAutoMode);
        modeToggle.setOnCheckedChangeListener((CompoundButton buttonView, boolean isChecked) -> {
            isAutoMode = isChecked;
            sendApiCommand("/mode", "{\"auto\": " + isAutoMode + "}");
            for (View b : arrowButtons) b.setEnabled(!isAutoMode);
        });

        setDirectionalTouch(btnUp, "haut");
        setDirectionalTouch(btnDown, "bas");
        setDirectionalTouch(btnLeft, "gauche");
        setDirectionalTouch(btnRight, "droite");
    }

    private void setDirectionalTouch(Button button, String direction) {
        button.setOnTouchListener((v, event) -> {
            if (isAutoMode) {
                if (event.getAction() == MotionEvent.ACTION_DOWN) {
                    runOnUiThread(() -> Toast.makeText(this, "Mode automatique activé. Basculez en mode manuel pour contrôler.", Toast.LENGTH_SHORT).show());
                }
                return false;
            }
            switch (event.getAction()) {
                case MotionEvent.ACTION_DOWN:
                    sendApiCommand("/move/start", "{\"direction\": \"" + direction + "\"}");
                    return true;
                case MotionEvent.ACTION_UP:
                case MotionEvent.ACTION_CANCEL:
                    sendApiCommand("/move/stop", "{\"direction\": \"" + direction + "\"}");
                    return true;
            }
            return false;
        });
    }

    private void sendApiCommand(String endpoint, String jsonBody) {
        executor.execute(() -> {
            try {
                URL url = new URL(esp32Ip + endpoint);
                HttpURLConnection conn = (HttpURLConnection) url.openConnection();
                conn.setRequestMethod("POST");
                conn.setRequestProperty("Content-Type", "application/json");
                conn.setDoOutput(true);

                try (OutputStream os = conn.getOutputStream()) {
                    os.write(jsonBody.getBytes());
                    os.flush();
                }

                int responseCode = conn.getResponseCode();
                runOnUiThread(() -> Toast.makeText(this, "Code: " + responseCode, Toast.LENGTH_SHORT).show());

            } catch (Exception e) {
                runOnUiThread(() -> Toast.makeText(this, "Erreur: " + e.getMessage(), Toast.LENGTH_LONG).show());
            }
        });
    }
} // Fin MainActivity.java
