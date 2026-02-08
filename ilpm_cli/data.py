from ilpm.data import IlPMData


class PackageData(IlPMData):
    FILENAME = "ilpm-package.json"

    PROPERTY = {
        "venv": {
            "type": "str",
            "generate": True,
            "default": ".venv"
        },
        "dependencies": {
            "type": "dict",
            "generate": True,
            "default": {}
        },
        "devDependencies": {
            "type": "dict",
            "generate": True,
            "default": {}
        }
    }