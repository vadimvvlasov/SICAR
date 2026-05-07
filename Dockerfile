ARG VARIANT="3.10"
FROM python:${VARIANT}

RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
    && apt-get -y install tesseract-ocr python3-opencv ccache \
    && ln -s /usr/bin/ccache /usr/local/bin/gcc \
    && ln -s /usr/bin/ccache /usr/local/bin/g++ \
    && ln -s /usr/bin/ccache /usr/local/bin/cc \
    && ln -s /usr/bin/ccache /usr/local/bin/c++

# Set ccache environment variables
ENV CCACHE_DIR=/tmp/ccache
ENV CCACHE_MAXSIZE=1G
ENV PATH="/usr/local/bin:${PATH}"

RUN pip install --upgrade pip

RUN pip install 'SICAR[paddle] @  git+https://github.com/urbanogilson/SICAR'

WORKDIR /sicar

# Download PaddleOCR models
RUN echo 'from paddleocr import PaddleOCR\nPaddleOCR(lang="en")' | python

ENTRYPOINT ["python"]