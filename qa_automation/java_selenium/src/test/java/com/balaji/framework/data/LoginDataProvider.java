package com.balaji.framework.data;

import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.testng.annotations.DataProvider;

import java.io.InputStream;
import java.util.List;
import java.util.Map;

public class LoginDataProvider {

    @DataProvider(name = "loginData")
    public static Object[][] loginData() throws Exception {

        ObjectMapper mapper = new ObjectMapper();

        InputStream input =
                LoginDataProvider.class
                        .getClassLoader()
                        .getResourceAsStream("login_test_data.json");

        if (input == null) {
            throw new RuntimeException(
                    "login_test_data.json not found in test resources"
            );
        }

        List<Map<String, Object>> data =
                mapper.readValue(
                        input,
                        new TypeReference<List<Map<String, Object>>>() {}
                );

        Object[][] result = new Object[data.size()][3];

        for (int i = 0; i < data.size(); i++) {

            result[i][0] = data.get(i).get("username");
            result[i][1] = data.get(i).get("password");
            result[i][2] = data.get(i).get("expectedSecureArea");
        }

        return result;
    }
}