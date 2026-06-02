import requests
from utils.logger import get_logger

logger = get_logger(__name__)

class APIUtils:
    @staticmethod
    def get(url, headers=None, params=None):
        logger.info(f"GET Request to: {url}")
        response = requests.get(url, headers=headers, params=params)
        logger.info(f"Response status: {response.status_code}")
        return response
        
    @staticmethod
    def post(url, data=None, json=None, headers=None):
        logger.info(f"POST Request to: {url}")
        response = requests.post(url, data=data, json=json, headers=headers)
        logger.info(f"Response status: {response.status_code}")
        return response
