# RESTful API 완전 가이드

## 1. REST란 무엇인가?

### REST의 정의
REST(Representational State Transfer)는 HTTP/1.0과 1.1의 스펙 작성에 참여하였고 아파치 HTTP 서버 프로젝트의 공동설립자인 로이 필딩(Roy Fielding)의 2000년 논문에서 처음 소개되었다.

발표 당시의 웹이 HTTP의 설계 상 우수성을 제대로 사용하지 못하고 있는 상황을 보고 웹의 장점을 최대한 활용할 수 있는 아키텍처로서 REST를 소개하였고, 이는 HTTP 프로토콜을 의도에 맞게 디자인하도록 유도하고 있다. **REST의 기본 원칙을 성실히 지킨 서비스 디자인을 "RESTful"이라고 표현한다.**

### REST의 핵심 개념
- **자원(Resource)**: 웹에서 식별 가능한 모든 것 (URI로 표현)
- **표현(Representation)**: 자원의 현재 상태를 나타내는 데이터
- **상태 전이(State Transfer)**: 클라이언트와 서버 간의 상호작용

### REST의 구성 요소
1. **URI (Uniform Resource Identifier)**: 자원을 표현한다
   - 동사보다는 명사를 사용할 것
   - 계층구조로 표현
   - 파일확장자는 생략함

2. **HTTP Method**: 기본 CRUD(행위)는 메서드로 표현
   - POST: Create
   - GET: Read
   - PUT: Update
   - DELETE: Delete

## 2. REST의 주요 특징과 제약 조건

### 2.1 Uniform Interface (유니폼 인터페이스)
URI로 지정한 리소스에 대한 조작을 통일되고 한정적인 인터페이스로 수행하는 아키텍처 스타일이다. 4가지 하위 제약이 있다:

#### a) 자원 식별
- URI를 통해 자원을 고유하게 식별한다
```
/users/123        # 123번 사용자
/posts/456        # 456번 게시글
```

#### b) 표현을 통한 자원 조작
- HTTP 메서드로 자원에 대한 행위를 표현한다
```
GET /users/123     # 사용자 조회
PUT /users/123     # 사용자 수정
DELETE /users/123  # 사용자 삭제
```

#### c) 자기 서술적 메시지 (Self-descriptiveness)
REST의 또 다른 큰 특징 중 하나는 REST API 메시지만 보고도 이를 쉽게 이해할 수 있는 자체 표현 구조로 되어 있다는 것이다.
```http
Content-Type: application/json
Accept: application/json
```

#### d) HATEOAS (Hypermedia as the Engine of Application State)
- 응답에 다음 가능한 행동에 대한 링크를 포함한다
```json
{
  "id": 123,
  "name": "김철수",
  "_links": {
    "self": "/users/123",
    "posts": "/users/123/posts",
    "edit": "/users/123/edit"
  }
}
```

### 2.2 Stateless (무상태성)
REST는 무상태성 성격을 갖는다. 다시 말해 작업을 위한 상태정보를 따로 저장하고 관리하지 않는다. 세션 정보나 쿠키정보를 별도로 저장하고 관리하지 않기 때문에 API 서버는 들어오는 요청만을 단순히 처리하면 된다. 이로 인해 서비스의 자유도가 높아지고 서버에서 불필요한 정보를 관리하지 않음으로써 구현이 단순해진다.

**예시:**
```http
# 잘못된 예 (상태 의존적)
GET /next-page

# 올바른 예 (무상태)
GET /users?page=2&size=10
```

### 2.3 Cacheable (캐시 가능)
REST의 가장 큰 특징 중 하나는 HTTP라는 기존 웹표준을 그대로 사용하기 때문에, 웹에서 사용하는 기존 인프라를 그대로 활용한다는 것이다. 따라서 HTTP가 가진 캐싱 기능이 적용 가능하다. HTTP 프로토콜 표준에서 사용하는 Last-Modified 태그나 E-Tag를 이용하면 캐싱 구현이 가능하다.

### 2.4 Client-Server 구조
REST 서버는 API 제공, 클라이언트는 사용자 인증이나 컨텍스트(세션, 로그인 정보) 등을 직접 관리하는 구조로 각각의 역할이 확실히 구분되기 때문에 클라이언트와 서버에서 개발해야 할 내용이 명확해지고 서로간 의존성이 줄어든다.

### 2.5 계층화 시스템 (Layered System)
REST 서버는 다중 계층으로 구성될 수 있으며 보안, 로드 밸런싱, 암호화 계층을 추가해 구조상의 유연성을 둘 수 있고 PROXY, 게이트웨이 같은 네트워크 기반의 중간매체를 사용할 수 있다.

### 2.6 주문형 코드 (Code on Demand) - 선택사항
- 서버에서 클라이언트로 실행 가능한 코드를 전송할 수 있다
- JavaScript, 애플릿 등

## 3. HTTP 메서드와 CRUD

| HTTP 메서드 | CRUD | 의미 | 예시 |
|-------------|------|------|------|
| POST | Create | 생성 | `POST /users` |
| GET | Read | 조회 | `GET /users/123` |
| PUT | Update | 전체 수정 | `PUT /users/123` |
| PATCH | Update | 부분 수정 | `PATCH /users/123` |
| DELETE | Delete | 삭제 | `DELETE /users/123` |

### 메서드별 특성

#### GET
- 안전하다 (Safe): 서버 상태를 변경하지 않는다
- 멱등적이다 (Idempotent): 여러 번 호출해도 결과가 같다

#### POST
- 안전하지 않다: 서버 상태를 변경한다
- 멱등적이지 않다: 호출할 때마다 새로운 자원이 생성될 수 있다

#### PUT
- 안전하지 않다
- 멱등적이다: 같은 데이터로 여러 번 호출해도 결과가 같다

#### DELETE
- 안전하지 않다
- 멱등적이다: 이미 삭제된 자원을 다시 삭제해도 결과가 같다

## 4. URI 설계 원칙

### 4.1 기본 원칙
1. **명사를 사용한다** - 동사보다는 명사로 자원을 표현
2. **복수형을 사용한다** - 컬렉션은 복수형으로 표현
3. **계층 관계를 명확히 한다** - 슬래시(/)로 계층 구조 표현
4. **소문자를 사용한다** - 대소문자 구분을 피하기 위해
5. **하이픈(-)을 사용한다** - 언더스코어(_) 대신 가독성을 위해

### 4.2 REST API 작성 시 유의사항
- **URI는 정보의 자원을 표현해야 한다**
  - 리소스명은 동사보다 명사를 사용할 것
  - /(슬래시)로 계층관계 표현
  - URI 마지막은 /(슬래시)를 사용하지 않음
  - 파일확장자는 사용하지 않음 - Accept header를 이용해서 파일종류 표현
  - _(언더스코어) 대신 가독성을 위해 -(대시)를 사용함

- **자원에 대한 행위는 HTTP Method(GET, POST, PUT, DELETE)로 표현한다**

- **Query Parameter 사용 지침**
  - REST API 또한 Query Parameter를 가질 수 있다
  - 다만 자원 자체를 가리키는 용도(이는 URL에 반드시 포함되어야 한다)가 아닌 응답데이터에 대한 filtering, sorting, searching 등의 부가작업을 지시할 용도로 사용되어야 한다

### 4.3 올바른 URI 예시
```
# 좋은 예
GET /users                    # 사용자 목록 조회
GET /users/123                # 특정 사용자 조회
POST /users                   # 새 사용자 생성
PUT /users/123                # 사용자 정보 수정
DELETE /users/123             # 사용자 삭제
GET /users/123/posts          # 특정 사용자의 게시글 목록
GET /users/123/posts/456      # 특정 사용자의 특정 게시글

# 피해야 할 예
GET /getUsers                 # 동사 사용 (잘못됨)
GET /user                     # 단수형 사용 (일관성 부족)
POST /users/delete/123        # URI에 동사 포함 (잘못됨)
GET /users/123/               # 마지막 슬래시 사용 (잘못됨)
GET /users.json               # 파일 확장자 사용 (잘못됨)
GET /users_list               # 언더스코어 사용 (권장하지 않음)
```

### 4.4 쿼리 매개변수 활용
```
GET /users?page=1&size=10&sort=name    # 페이징, 정렬
GET /posts?category=tech&status=published  # 필터링
GET /products?search=smartphone         # 검색
```

## 5. HTTP 상태 코드

### 5.1 성공 응답 (2xx)
- **200 OK**: 요청 성공
- **201 Created**: 자원 생성 성공
- **204 No Content**: 성공했지만 응답 본문 없음

### 5.2 클라이언트 오류 (4xx)
- **400 Bad Request**: 잘못된 요청
- **401 Unauthorized**: 인증 필요
- **403 Forbidden**: 권한 없음
- **404 Not Found**: 자원을 찾을 수 없음
- **409 Conflict**: 충돌 (중복 생성 등)

### 5.3 서버 오류 (5xx)
- **500 Internal Server Error**: 서버 내부 오류
- **502 Bad Gateway**: 게이트웨이 오류
- **503 Service Unavailable**: 서비스 이용 불가

## 6. 실제 API 예시

### 사용자 관리 API

#### 사용자 목록 조회
```http
GET /api/v1/users?page=1&size=10
Accept: application/json

Response:
HTTP/1.1 200 OK
Content-Type: application/json

{
  "users": [
    {
      "id": 1,
      "name": "김철수",
      "email": "kim@example.com",
      "createdAt": "2024-01-01T10:00:00Z"
    }
  ],
  "pagination": {
    "page": 1,
    "size": 10,
    "total": 100
  }
}
```

#### 사용자 생성
```http
POST /api/v1/users
Content-Type: application/json

{
  "name": "이영희",
  "email": "lee@example.com"
}

Response:
HTTP/1.1 201 Created
Content-Type: application/json
Location: /api/v1/users/2

{
  "id": 2,
  "name": "이영희",
  "email": "lee@example.com",
  "createdAt": "2024-01-02T10:00:00Z"
}
```

## 7. REST API 설계 모범 사례

### 7.1 버전 관리
```
# URL 경로에 버전 포함
/api/v1/users
/api/v2/users

# 헤더를 통한 버전 관리
Accept: application/vnd.api+json;version=1
```

### 7.2 오류 처리
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "입력 데이터가 유효하지 않습니다",
    "details": [
      {
        "field": "email",
        "message": "이메일 형식이 올바르지 않습니다"
      }
    ]
  }
}
```

### 7.3 보안 고려사항
- HTTPS 사용 필수
- API 키 또는 OAuth 토큰을 통한 인증
- 입력 데이터 검증
- 율제한(Rate Limiting) 적용

### 7.4 문서화
- OpenAPI(Swagger) 사용 권장
- 요청/응답 예시 포함
- 오류 코드와 메시지 명시

## 8. RESTful API의 장단점

### 장점
- **단순성**: HTTP 프로토콜을 그대로 활용
- **확장성**: 무상태성으로 인한 수평 확장 용이
- **유연성**: 다양한 데이터 형식 지원
- **캐시 활용**: 성능 향상 가능
- **표준화**: 널리 알려진 규칙과 패턴

### 단점
- **Over-fetching/Under-fetching**: 필요한 데이터만 정확히 가져오기 어려움
- **다중 요청**: 관련 데이터 조회 시 여러 번의 요청 필요
- **실시간 통신 제한**: 요청-응답 모델의 한계

## 9. REST 대안 기술

**GraphQL**

- 클라이언트가 필요한 데이터만 요청 가능
- 단일 엔드포인트 사용
- 강한 타입 시스템

**gRPC**
- 고성능 RPC 프레임워크
- Protocol Buffers 사용
- 스트리밍 지원

## 참고 자료
- [REST 논문 원문](https://www.ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm)
- [HTTP 표준 문서](https://tools.ietf.org/html/rfc7231)
- [RESTful API 설계 가이드](https://restfulapi.net/)
- [Poiemaweb REST API 가이드](https://poiemaweb.com/js-rest-api)
- [Toast Meetup REST API 가이드](http://meetup.toast.com/posts/92)
