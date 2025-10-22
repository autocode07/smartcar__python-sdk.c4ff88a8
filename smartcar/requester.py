import platform
import requests
from . import exceptions as E
from . import __version__


def call(method, url, **kwargs):
    """ Attachs the kwargs into the headers, sends the request to the Smartcar API
        and handles all error cases

    Args:
        method (str): HTTP method
        url (str): url of the request
        **kwargs: parameters for the request

    Returns:
        dict: response from the request to the Smartcar API

    """
    if 'headers' not in kwargs:
        kwargs['headers'] = {}
    kwargs['headers']['User-Agent'] = 'Smartcar/{} ({}; {}) Python v{}'.format(
        __version__,
        platform.system(),
        platform.machine(),
        platform.python_version()
    )

    response = requests.request(method, url, timeout=310, **kwargs)
    code = response.status_code
    body = response.json()

    if response.ok:
        return response
    elif code == 400:
        raise E.ValidationException(response)
    elif code == 401:
        raise E.AuthenticationException(response)
    elif code == 403:
        raise E.PermissionException(response)
