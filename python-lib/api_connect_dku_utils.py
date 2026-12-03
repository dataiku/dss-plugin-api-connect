import json
import math
from collections import defaultdict
from pathlib import Path
from jsonpath_ng.ext import parse
from api_connect_safe_logger import SafeLogger


logger = SafeLogger("api-connect plugin utils")


def get_plugin_version():
    manifest_path = Path(__file__).resolve().parents[1] / "plugin.json"
    try:
        with manifest_path.open(encoding="utf-8") as manifest:
            return json.load(manifest)["version"]
    except (OSError, ValueError, KeyError, TypeError) as error:
        logger.warning("Could not read the API Connect version from plugin.json ({})".format(error))
        return "unknown"


def get_dku_key_values(endpoint_query_string):
    return {key_value.get("from"): key_value.get("to") for key_value in endpoint_query_string if key_value.get("from")}


def get_dku_duplicated_key_values(endpoint_query_string):
    result = defaultdict(list)
    for kv in endpoint_query_string:
        if kv.get('from') and kv.get('to'):
            result[kv['from'].strip()].append(kv['to'].strip())
    return dict(result)


def get_endpoint_parameters(configuration):
    endpoint_parameters = [
        "endpoint_url",
        "http_method",
        "endpoint_query_string",
        "endpoint_body",
        "endpoint_headers",
        "body_format",
        "text_body",
        "key_value_body",
        "extraction_key",
        "raw_output",
        "ignore_ssl_check",
        "redirect_auth_header",
        "timeout",
        "requests_per_minute",
        "pagination_type",
        "next_page_url_key", "is_next_page_url_relative", "next_page_url_base",
        "cursor_next_token_path", "cursor_query_param", "cursor_initial_token",
        "top_key", "skip_key", "maximum_number_rows",
        "use_mtls", "mtls_certificate_path", "mtls_key_path",
        "force_csv_parameters", "csv_delimiter",
        "csv_doublequote", "csv_escapechar", "csv_lineterminator",
        "csv_quotechar", "csv_quoting", "csv_skipinitialspace"
    ]
    parameters = {
        endpoint_parameter: configuration.get(endpoint_parameter) for endpoint_parameter in endpoint_parameters if configuration.get(endpoint_parameter) is not None
    }
    return parameters


def get_secure_credentials(configuration):
    secure_credentials = {}
    auth_type = configuration.get("auth_type")
    if auth_type:
        secure_credentials["auth_type"] = auth_type
    if auth_type == "secure_basic":
        secure_credentials["login_type"] = configuration.get("login_type")
        secure_basic = configuration.get("secure_basic", {})
        secure_token = secure_basic.pop("secure_token", {})
        secure_credentials.update(secure_basic)
        secure_credentials.update(secure_token)

    if auth_type == "secure_oauth":
        secure_credentials["login_type"] = "bearer_token"
        secure_oauth = configuration.get("secure_oauth", {})
        secure_credentials["token"] = secure_oauth.pop("secure_token")
        secure_credentials.update(secure_oauth)

    if auth_type == "secure_oauth_refresh_token_rotation":
        secure_credentials["login_type"] = "bearer_token"
        secure_oauth = configuration.get("secure_oauth_refresh_token_rotation", {})
        secure_credentials["token"] = secure_oauth.pop("secure_token")
        secure_credentials.update(secure_oauth)
    return secure_credentials


def parse_keys_for_json(items):
    ret = {}
    for key in items:
        value = items.get(key)
        if isinstance(value, dict) or isinstance(value, list):
            ret.update({key: json.dumps(value)})
        elif value is None:
            continue
        else:
            ret.update({key: value})
    return ret


def get_value_from_path(dictionary, path, default=None, can_raise=True):
    ret = dictionary
    for key in path:
        if isinstance(ret, dict) and (key in ret):
            ret = ret.get(key)
        else:
            error_message = "The extraction path {} was not found in the incoming data".format(path)
            if can_raise:
                raise ValueError(error_message)
            elif default:
                return default  # [{"error": error_message}]
            else:
                return None
    return ret


def template_dict(dictionnary, **kwargs):
    """ Recurses into dictionnary and replace template {{keys}} with the matching values present in the kwargs dictionnary"""
    ret = dict.copy(dictionnary)
    for key in ret:
        if isinstance(ret[key], dict):
            ret[key] = template_dict(ret[key], **kwargs)
        if is_string(ret[key]):
            ret[key] = format_template(ret[key], **kwargs)
    return ret


def format_template(template, allow_list=False, **kwargs):
    """
    Replace {{key}} in template with the value(s) in the kwargs dictionnary.
    If allow_list is False, list inputs will be joined into a comma-separated string (for headers).
    If allow_list is True, lists will be returned as lists (for query params).
    """
    def replace_in(template):
        formated = template
        for key, value in kwargs.items():
            formated = formated.replace(f"{{{{{key}}}}}", str(value))
        return formated
    if template is None:
        return None
    elif isinstance(template, list):
        replaced_list = [replace_in(item) for item in template]
        if allow_list:
            return replaced_list
        else:
            # To handle headers
            return ", ".join(replaced_list)
    elif isinstance(template, str):
        return replace_in(template)
    else:
        return template


def is_string(data):
    data_type = type(data).__name__
    return data_type in ["str", "unicode"]


def extract_key_using_json_path(json_dictionary, json_path):
    matches = parse(json_path).find(json_dictionary)
    if matches:
        res = matches[0].value
        return res
    else:
        return None


def is_reponse_xml(response):
    content_types = response.headers.get("Content-Type", "").split(";")
    for content_type in content_types:
        if content_type in ["text/xml", "application/soap+xml", "application/xml", "application/atom+xml", "application/rss+xml"]:
            return True
    return False


def xml_to_json(content):
    import xmltodict
    json_response = None
    try:
        json_response = xmltodict.parse(content)
    except Exception as error:
        logger.error("XML to JSON conversion failed, processing as STRING ({})".format(error))
        json_response = content
    return json_response


def decode_csv_data(data, csv_configuation):
    import csv
    import io
    json_data = None
    data = decode_bytes(data)
    logger.info("Sniffing potential csv data")
    try:
        sniffer = csv.Sniffer()
        dialect = sniffer.sniff(data)
        logger.info(
            "Decoding CSV method 1 with delim='{}', dbl='{}', esc='{}', lnt='{}', qtchr='{}', qtng='{}', skip='{}'".format(
                dialect.delimiter,
                dialect.doublequote,
                dialect.escapechar,
                dialect.lineterminator.encode(encoding="utf-8"),
                dialect.quotechar,
                dialect.quoting,
                dialect.skipinitialspace
            )
        )
    except Exception as error:
        logger.error("Could not sniff csv dialect. Error={}".format(error))
        # dialect = "excel"
        dialect = csv.Dialect()
        dialect.delimiter = ','
        dialect.quotechar = '"'
        dialect.doublequote = True
        dialect.skipinitialspace = False
        dialect.lineterminator = '\r\n'
        dialect.quoting = 0
    dialect = update_csv_dialect(csv_configuation, dialect)
    if not csv_configuation.get("force_csv_parameters", False):
        #  For back compatibility reason, if csv params are not forced,
        # we try the old method first.
        try:
            reader = csv.DictReader(
                io.StringIO(data),
                dialect=dialect
            )
            json_data = list(reader)
        except Exception as error:
            logger.error("Could not extract csv data. Error={}. Trying method 2.".format(error))
            json_data = decode_csv_data_m2(data, dialect)
    else:
        logger.error("CSV parameters are forced, trying method 2")
        json_data = decode_csv_data_m2(data, dialect)
    return json_data


def update_csv_dialect(config, input_dialect):
    if config.get("force_csv_parameters", False):
        logger.info("Updating csv parameters with ")
        csv_delimiter = config.get("csv_delimiter")
        if csv_delimiter:
            input_dialect.delimiter = csv_delimiter
            logger.info("delimiter={}".format(csv_delimiter))
        csv_doublequote = config.get("csv_doublequote", None)
        if csv_doublequote:
            input_dialect.doublequote = csv_doublequote == "double_quote"
            logger.info("doublequote={}".format(input_dialect.doublequote))
        csv_escapechar = config.get("csv_escapechar", "")
        if csv_escapechar:
            input_dialect.escapechar = csv_escapechar
            logger.info("escapechar={}".format(csv_escapechar))
        csv_lineterminator = config.get("csv_lineterminator", "")
        if csv_lineterminator:
            input_dialect.lineterminator = csv_lineterminator
            logger.info("lineterminator={}".format(csv_lineterminator))
        csv_quotechar = config.get("csv_quotechar", "")
        if csv_quotechar:
            input_dialect.quotechar = csv_quotechar
            logger.info("quotechar={}".format(csv_quotechar))
        csv_quoting = config.get("csv_quoting", None)
        if csv_quoting is not None:
            input_dialect.quoting = csv_quoting
            logger.info("quoting={}".format(csv_quoting))
        csv_skipinitialspace = config.get("csv_skipinitialspace", None)
        if csv_skipinitialspace:
            input_dialect.skipinitialspace = csv_skipinitialspace == "skip"
            logger.info("skipinitialspace={}".format(input_dialect.skipinitialspace))
    return input_dialect


def decode_csv_data_m2(data, dialect):
    import csv
    json_data = None
    try:
        json_data = []
        headers = []
        for row in csv.reader(data.splitlines(), dialect=dialect):
            if not headers:
                headers = row
            else:
                output_row = {}
                for header, item in zip(headers, row):
                    output_row[header] = item
                json_data.append(output_row)
    except Exception as error:
        logger.error("Could not extract csv data. Error={}".format(error))
        json_data = data
    return json_data


def de_NaN(cell_content):
    if isinstance(cell_content, float):
        if math.isnan(cell_content):
            return ''
    return cell_content


def decode_bytes(content):
    if isinstance(content, bytes):
        content = content.decode()
    return content


def get_user_secrets(configuration):
    should_use_user_secrets = configuration.get("should_use_user_secrets", False)
    if should_use_user_secrets:
        import dataiku
        logger.info("Using user's secrets:")
        client = dataiku.api_client()
        auth_info = client.get_auth_info(with_secrets=True)
        secrets = auth_info.get("secrets", [])
        user_secrets = {}
        for secret in secrets:
            logger.info("\t-'{}'".format(secret.get("key")))
            user_secrets[secret.get("key")] = secret.get("value")
        return user_secrets
    return {}


def join_url(base_url, segment):
    # urllib.parse.urljoin can't be used here:
    # urllib.parse.urljoin("https://services.odata.org/V3/Northwind/Northwind.svc", "Order_Details?$skiptoken=10436,75")
    # -> https://services.odata.org/V3/Northwind/Order_Details?$skiptoken=10436,75 -> 404
    base_url = base_url or ""
    base_url = base_url.strip("/")
    segments = [base_url]
    if segment:
        segment = segment.lstrip("/")
        segments.append(segment)
    return "/".join(segments)


def get_retry_handler_parameters_from_config(config):
    backoff_type = initial_delay = maximum_number_of_retries = maximum_duration_of_retry = status_codes_to_retry = None
    http_errors_retry_strategy = config.get("http_errors_retry_strategy", None)
    if not http_errors_retry_strategy:
        return backoff_type, initial_delay, maximum_number_of_retries, maximum_duration_of_retry, status_codes_to_retry
    if http_errors_retry_strategy in ["linear", "exponential"]:
        backoff_type = http_errors_retry_strategy
    if backoff_type == "linear":
        initial_delay = config.get("http_errors_delay")
        maximum_number_of_retries = config.get("http_errors_maximum_retries", None)
    if backoff_type == "exponential":
        initial_delay = config.get("http_errors_initial_delay")
        maximum_duration_of_retry = config.get("http_errors_maximum_delay", None)
    if backoff_type:
        status_codes_to_retry = config.get("http_errors_to_retry", [])
    return backoff_type, initial_delay, maximum_number_of_retries, maximum_duration_of_retry, status_codes_to_retry
