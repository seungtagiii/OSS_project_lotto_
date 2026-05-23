# 오픈소스SW기초 2분반
32210736 김성택

## project: 6/45 Lotto 사이트 만들기
**task**

Django와 Docker를 사용하여 6/45 Lotto 웹 사이트를 개발합니다.

- 일반 사용자는 복권 구매(수동 번호 및 자동 번호), 당첨 확인 기능 제공
- 관리자는 판매 내역 확인, 추첨 기능, 당첨 내역 확인 기능 제공
- 서비스 환경은 Docker를 사용하여 multi-container로 구성할 것
    - 시스템 설계, 구현 과정, 테스트 결과를 상세히 기록한 보고서를 제출할 것
    - 소스 코드는 보고서 내에 GitHub 링크로 명시할 것
    - AI 도구를 사용할 경우 사용 내역을 명확히 제시할 것

---

## 서비스 기획

### **Django MTV 아키텍처**

Model: DrawRound, Ticket 모델을 정의하여 회차, 복권 구매 정보, 당첨 결과를
데이터베이스에 저장
View: 회원가입, 로그인, 복권 구매, 구매 내역, 당첨 확인, 관리자 추첨 및 판매 내역 조회
로직 처리
Template: 사용자 화면과 관리자 화면을 HTML로 구성
URLconf: 요청 URL을 적절한 View 함수와 연결

**파이프라인**

사용자 요청→lottosite/urls.py→lotto/urls.py→lotto/views.py→lotto/models.py→
lotto/templates/lotto/*.html→사용자 응답 화면

### **Docker 멀티 콘테이너**

웹: Django 기반 6/45 로또 웹 애플리케이션 실행
데이터베이스: PostgreSQL 데이터베이스 실행 및 서비스 데이터 저장

**파이프라인**

사용자 브라우저→[web 컨테이너]→jango 웹 애플리케이션→Docker bridge network→[db 컨테이너]
→PostgreSQL 데이터베이스
