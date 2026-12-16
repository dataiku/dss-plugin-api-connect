class DKUConstants(object):
    API_RESPONSE_KEY = "api_response"
    FORBIDDEN_KEYS = ["token", "password", "proxy_password",
                      "api_key_value", "secure_token", "mtls_key_path", "mtls_certificate_path"]
    FORM_DATA_BODY_FORMAT = "FORM_DATA"
    RAW_BODY_FORMAT = "RAW"
    MULTIPART_FORM_DATA_BODY_FORMAT = "MULTIPART_FORM_DATA"
    REPONSE_ERROR_KEY = "dku_error"
