"""Manual smoke runner for the Vocollect simulator."""

import logging


def run():
    import mock_catalyst
    from mock_catalyst import EndOfApplication
    from main import main

    mock_catalyst.environment_properties['Device.Id'] = 'simulator'
    mock_catalyst.environment_properties['Operator.Id'] = 'test-operator'

    try:
        main()
    except EndOfApplication:
        print('Application ended')


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    run()
