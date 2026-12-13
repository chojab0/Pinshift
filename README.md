# PinShift

아이폰 단독으로 위치를 바꾸는 앱. 컴퓨터 없이, iOS 27의 **기기 내 페어링**으로 지도에서 고른 곳으로 위치를 옮깁니다.

- 지도 탭 → 핀 → **이동** 한 번이면 끝 (위치 변경 중에도 바로 순간이동)
- 장소 검색, 즐겨찾기, 최근 기록
- **목적지**를 정하면 현재 위치에서 핀까지 도로 경로를 따라 자동 이동. 이동 중에도 걷기 / 달리기 / 자전거 / 자동차 / 고속(지하철) 속도를 실시간으로 바꿀 수 있음
- 조이스틱으로 걷기 / 달리기 / 자전거 / 자동차 / 고속(지하철) 이동
- Apple 지도 도로·보도를 따라가는 경로 이동, 지도에 직접 그린 경로, GPX 불러오기·내보내기
- 백그라운드 유지, 상태 표시, 연결이 끊기면 알림
- 모든 처리는 기기 안에서. 계정도 분석 도구도 없음

> 위치는 Apple의 **개발자 위치 서비스**(DVT location simulation)를 통해 `locationd`에 주입됩니다. Wi‑Fi 조회가 아니라 시스템이 인식하는 위치라서 지도 앱들이 그대로 따라옵니다.

## 설치 (SideStore)

1. [Releases](../../releases)에서 `PinShift.ipa`를 내려받습니다.
2. SideStore에서 **+** → 받은 `.ipa` 선택 → 본인 Apple ID로 서명 → 홈 화면에 **PinShift**가 생깁니다.
3. 이 저장소의 빌드는 **서명이 없는 빌드**입니다. 서명은 SideStore가 합니다.

Bundle ID: `com.chojab0.pinshift`

## 처음 설정

### 1) LocalDevVPN 설치

App Store에서 **LocalDevVPN**을 설치하고 연결하세요(기본 터널 IP `10.7.0.1`). 앱이 위치 시스템과 통신할 때 쓰는 루프백 터널입니다.

### 2) 페어링 — iOS 27, 컴퓨터 없이

1. PinShift → **설정 → 이 아이폰에서 페어링 → 페어링 시작**
2. 로컬 네트워크(와 위치·알림)를 허용하고 PinShift를 켜 둡니다.
3. **설정 › 개인정보 보호 및 보안 › 개발자 모드 › Pair with Host**로 이동
4. 목록에서 **PinShift** → **페어링**
5. 먼저 아이폰 **잠금 해제 암호**를 입력합니다.
6. 두 번째 창이 뜨면 PinShift가 보여 주는 **6자리 코드**를 입력합니다(알림 배너로도 옵니다).

### 3) 페어링 — iOS 18~26

컴퓨터에서 [idevice_pair](https://github.com/jkcoxson/idevice_pair/releases)로 **RPPairing** 파일을 만들어 AirDrop으로 PinShift에 넘기거나, plist 내용을 복사해 **클립보드에서 붙여넣기** 하세요. (SideStore의 `.mobiledevicepairing` 파일이 아닙니다.)

### 4) 이동

Wi‑Fi 상태에서 핀을 놓고 **이동**을 누르세요. 첫 이동만 Wi‑Fi에서 시작하면 그 뒤로는 셀룰러에서도 유지됩니다.

## 소스에서 빌드

Apple Developer 계정(무료 포함)이 필요합니다. 배포된 IPA는 서명이 없어서 필요 없습니다.

```bash
brew install xcodegen
xcodegen generate
xcodebuild -project PinShift.xcodeproj -scheme PinShift -configuration Release \
  -destination 'generic/platform=iOS' DEVELOPMENT_TEAM=YOUR_TEAM_ID build
```

## 자동 빌드 (GitHub Actions)

`.github/workflows/build.yml`이 `macos-26` 러너에서 `xcodegen` + `xcodebuild`로 서명 없는 `.ipa`를 만들고, 태그(`v*`)를 푸시하면 Release에 `PinShift.ipa`로 올립니다. `main` 푸시에서는 Actions 아티팩트로만 남습니다.

## 라이선스

MIT. [LICENSE](LICENSE)를 참고하세요.

이 앱은 MIT 라이선스 오픈소스 [Locus](https://github.com/ChrisMack32/Locus)를 기반으로, 한국어 UI와 이름·번들 ID만 바꿔 빌드한 것입니다. 위치 주입 엔진은 `Vendor/idevice`의 idevice FFI(MIT)를 그대로 씁니다. 원저작자 고지는 [NOTICE](NOTICE)에 있습니다.

PinShift는 독립적인 프로젝트이며 Mirage / Wapixel과 무관합니다.
