나만의 도수 측정 프로그램

포함 기능
- 시작 이미지 -> 설명 이미지 -> 촬영 안내 이미지 순서로 탭 전환
- 휴대폰 후면 카메라 실행
- 20초 동안 촬영하면서 4초 간격으로 총 6장의 프레임 확보
- 촬영 사진을 OpenAI Responses API로 전송해 볼록/오목/판단 어려움 분류
- 분류 결과에 맞는 결과 이미지 표시

중요한 한계
- 이 앱은 사진으로 렌즈 종류를 실험용으로 분류하는 시제품입니다.
- 사진만으로 실제 안경 디옵터를 측정할 수 있는 보정 데이터나 검증된 공식이 없습니다.
- 그래서 숫자 디옵터를 만들지 않고 결과 이미지의 빈칸에 '측정 불가'를 표시합니다.
- 안경 처방이나 시력 판단에 사용하지 마세요.

Replit 배포 방법
1. Replit에서 새 Python 앱을 만들고 이 ZIP의 파일을 업로드합니다.
2. Replit의 Secrets에 OPENAI_API_KEY를 추가하고 실제 API 키를 값으로 입력합니다.
3. 필요하면 OPENAI_MODEL을 gpt-6.3-astra로 추가합니다. 기본값도 gpt-6.3-astra입니다.
4. 패키지 설치 명령: pip install -r requirements.txt
5. 실행 명령: gunicorn app:app --bind 0.0.0.0:3000
6. 웹 앱으로 배포(Publish/Deploy)합니다.
7. 생성된 HTTPS 링크를 휴대폰에서 열고 카메라 권한을 허용합니다.

보안
- API 키를 app.py나 index.html에 붙여 넣지 마세요.
- API 키는 Replit Secrets에만 저장합니다.
- 실제 사용자 얼굴이 포함되지 않도록 렌즈와 물체만 촬영하세요.
- API 사용은 별도 비용이 발생할 수 있습니다. 보호자와 함께 API 이용 및 비용을 확인하세요.

로컬 실행(컴퓨터)
- pip install -r requirements.txt
- .env.example을 복사해 .env로 이름을 바꾸고 API 키를 입력합니다.
- python app.py
- 브라우저에서 http://127.0.0.1:5000 접속
