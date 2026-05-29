from fastapi.encoders import jsonable_encoder

from lib.render_api import render_detail

def response_error(title : str, message : str):
    """
    Generate an error response with the specified title and message.

    Args:
        title (str): The title of the error response
        message (str): The error message to be displayed

    Returns:
        dict: A formatted error response containing:
            - status: False
            - title: Provided title
            - module: 'list'
            - message: Provided message
            - data: Empty list
            - total_record: 0
            - offset: 0
            - limit: 1
    """
    return render_detail(
        status       = False,
        title        = title,
        module       = 'list',
        message      = message,
        data         = [],
        total_record = 0,
        offset       = 0,
        limit        = 1,
    )
    
def success_response(title : str, data : dict, offset : int = 0, limit : int = 1, total_record : int = 0):
    """
    Generate a success response with the specified data and pagination parameters.

    Args:
        title (str): The title of the success response
        data (dict): The data to be included in the response
        offset (int, optional): The offset for pagination. Defaults to 0.
        limit (int, optional): The limit for pagination. Defaults to 1.
        total_record (int, optional): The total number of records. Defaults to 0.

    Returns:
        dict: A formatted success response containing:
            - status: True
            - title: Provided title
            - module: 'list'
            - message: 'Data retrieved successfully'
            - data: JSON encoded provided data
            - total_record: Provided total_record
            - offset: Provided offset
            - limit: Provided limit
    """
    return render_detail(
        status       = True,
        title        = title,
        module       = 'list',
        message      = 'Data retrieved successfully',
        data         = jsonable_encoder(data),
        total_record = total_record,
        offset       = offset,
        limit        = limit,
    )