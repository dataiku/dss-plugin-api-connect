from dataiku.connector import Connector
from dataikuapi.utils import DataikuException
from api_connect_safe_logger import SafeLogger
from api_connect_rest_api_client import RestAPIClient
from api_connect_dku_utils import (
    get_dku_key_values, get_endpoint_parameters, get_plugin_version,
    parse_keys_for_json, get_value_from_path, get_secure_credentials,
    decode_csv_data, decode_bytes, get_user_secrets, get_retry_handler_parameters_from_config
)
from api_connect_dku_constants import DKUConstants
import json
from api_connect_retry_handler import RetryHandler


logger = SafeLogger("api-connect plugin", forbidden_keys=DKUConstants.FORBIDDEN_KEYS)


class RestAPIConnector(Connector):

    def __init__(self, config, plugin_config):
        Connector.__init__(self, config, plugin_config)  # pass the parameters to the base class
        logger.info('API-Connect plugin connector v{}'.format(get_plugin_version()))
        logger.info("config={}".format(logger.filter_secrets(config)))
        endpoint_parameters = get_endpoint_parameters(config)
        secure_credentials = get_secure_credentials(config)
        credential = config.get("credential", {})
        custom_key_values = get_dku_key_values(config.get("custom_key_values", {}))
        user_secrets = get_user_secrets(config)
        custom_key_values.update(user_secrets)
        backoff_type, initial_delay, maximum_number_of_retries, maximum_duration_of_retry, status_codes_to_retry = get_retry_handler_parameters_from_config(config)
        retry_handler = None
        if backoff_type:
            retry_handler = RetryHandler(
                backoff_type=backoff_type, initial_delay=initial_delay, maximum_number_of_retries=maximum_number_of_retries,
                maximum_duration_of_retry=maximum_duration_of_retry, status_codes_to_retry=status_codes_to_retry
            )
        self.client = RestAPIClient(credential, secure_credentials, endpoint_parameters, custom_key_values, retry_handler=retry_handler)
        extraction_key = endpoint_parameters.get("extraction_key", None)
        self.extraction_key = extraction_key or ''
        self.extraction_path = self.extraction_key.split('.')
        self.raw_output = endpoint_parameters.get("raw_output", None)
        self.maximum_number_rows = config.get("maximum_number_rows", -1)
        self.display_metadata = config.get("display_metadata", False)
        self.csv_configuration = config

    def get_read_schema(self):
        # In this example, we don't specify a schema here, so DSS will infer the schema
        # from the columns actually returned by the generate_rows method
        return None

    def generate_rows(self, dataset_schema=None, dataset_partitioning=None,
                      partition_id=None, records_limit=-1):
        is_records_limit = (records_limit > 0) or (self.maximum_number_rows > 0)
        if self.maximum_number_rows > 0:
            records_limit = self.maximum_number_rows
        record_count = 0
        while self.client.has_more_data():
            json_response = self.client.paginated_api_call()
            metadata = self.client.get_metadata() if self.display_metadata else None
            if self.extraction_key:
                data = get_value_from_path(json_response, self.extraction_path)
            else:
                data = json_response
            if not data:
                record_count += 1
                yield {
                    DKUConstants.API_RESPONSE_KEY: None
                }
            elif isinstance(data, list):
                record_count += len(data)
                for row in data:
                    yield self.format_output(row, metadata)
            elif isinstance(data, dict):
                record_count += 1
                yield self.format_output(data, metadata)
            else:
                csv_data = decode_csv_data(data, self.csv_configuration)
                if csv_data:
                    record_count += len(csv_data)
                    for row in csv_data:
                        yield self.format_output(row, metadata)
                else:
                    record_count += 1
                    yield {
                        DKUConstants.API_RESPONSE_KEY: decode_bytes(data)
                    }
            if is_records_limit and record_count >= records_limit:
                break

    def format_output(self, item, metadata=None):
        output = metadata or {}
        if self.raw_output:
            output.update({
                DKUConstants.API_RESPONSE_KEY: json.dumps(item)
            })
        else:
            output.update(parse_keys_for_json(item))
        return output

    def get_writer(self, dataset_schema=None, dataset_partitioning=None,
                   partition_id=None):
        """
        Returns a writer object to write in the dataset (or in a partition).

        The dataset_schema given here will match the the rows given to the writer below.

        Note: the writer is responsible for clearing the partition, if relevant.
        """
        raise DataikuException("Unimplemented")

    def get_partitioning(self):
        """
        Return the partitioning schema that the connector defines.
        """
        raise DataikuException("Unimplemented")

    def list_partitions(self, partitioning):
        """Return the list of partitions for the partitioning scheme
        passed as parameter"""
        return []

    def partition_exists(self, partitioning, partition_id):
        """Return whether the partition passed as parameter exists

        Implementation is only required if the corresponding flag is set to True
        in the connector definition
        """
        raise DataikuException("unimplemented")

    def get_records_count(self, partitioning=None, partition_id=None):
        """
        Returns the count of records for the dataset (or a partition).

        Implementation is only required if the corresponding flag is set to True
        in the connector definition
        """
        raise DataikuException("unimplemented")


class CustomDatasetWriter(object):
    def __init__(self):
        return

    def write_row(self, row):
        """
        Row is a tuple with N + 1 elements matching the schema passed to get_writer.
        The last element is a dict of columns not found in the schema
        """
        raise DataikuException("unimplemented")

    def close(self):
        return
