import locale
import os
import platform
import random
import sys

# yes, bringing in openssl is completely necessary for proper operation of trumpscript
import ssl

from trumpscript.constants import ERROR_CODES

class Utils:
    class SystemException(Exception):
        def __init__(self, msg_code) -> Exception:
            """
            Get the error from the error code and throw Exception
            :param msg_code: the code for the error
            :return: The new Exception
            """
            if msg_code in ERROR_CODES:
                Exception.__init__(self, random.choice(ERROR_CODES[msg_code]))
            else:
                Exception.__init__(self, random.choice(ERROR_CODES['default']))

    @staticmethod
    def verify_system(warn=True) -> None:
        """
        Verifies that this system is Trump-approved, throwing
        a SystemException otherwise
        :return:
        """
        Utils.no_wimps()

    @staticmethod
    def warn(str, *args) -> None:
        """
        Prints a warning to stderr with the specified format args
        :return:
        """
        print('WARNING: ' + (str % args), file=sys.stderr)
