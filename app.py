import argparse

from core.application import Application



def main():

    parser = argparse.ArgumentParser(
        description="User Behavior Analyzer"
    )


    parser.add_argument(
        "--file",
        required=True,
        help="Input dataset path"
    )


    args = parser.parse_args()


    application = Application()


    application.execute(
        args.file
    )



if __name__ == "__main__":

    main()