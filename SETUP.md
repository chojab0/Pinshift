# PinShift — 설치와 첫 이동

## 1. IPA 설치 (SideStore)

[Releases](../../releases)의 최신 `PinShift.ipa`(또는 직접 빌드한 것)를 SideStore, AltStore, Feather, Sideloadly 등으로 설치하세요.

Bundle ID: `com.chojab0.pinshift`

### LiveContainer

LiveContainer 안에서는 파일 선택기가 자주 막힙니다. 다음 중 하나를 쓰세요.

1. LiveContainer에서 **PinShift** 길게 누르기 → **Settings** → **Fix File Picker** 켜고 다시 불러오기
2. 페어링 파일을 **공유 → LiveContainer → PinShift**로 넘기기
3. RPPairing plist 내용을 복사해 PinShift의 **클립보드에서 붙여넣기** 사용

## 2. 페어링

### iOS 27 — 컴퓨터 없이

1. PinShift → **설정 → 이 아이폰에서 페어링 → 페어링 시작**
2. **로컬 네트워크**(필요하면 위치·알림도) 허용
3. PinShift를 켜 둔 채로 **설정 › 개인정보 보호 및 보안 › 개발자 모드 › Pair with Host**
4. 목록에서 **PinShift** → **페어링**
5. 아이폰 **잠금 해제 암호** 먼저 입력
6. 다음 창에서 PinShift가 보여 주는 **6자리 코드** 입력(알림 배너로도 옴)
7. 끝 — RPPairing 파일이 기기에 저장됩니다.

### iOS 18~26

1. 컴퓨터에서 [idevice_pair](https://github.com/jkcoxson/idevice_pair/releases) 내려받기
2. 아이폰 연결 → 잠금 해제 → 신뢰
3. **RPPairing** 파일 생성(lockdown/SideStore `.mobiledevicepairing` 아님)
4. AirDrop/공유 → **PinShift**로 열기, **불러오기**, 또는 **클립보드에서 붙여넣기**

## 3. LocalDevVPN

[LocalDevVPN](https://apps.apple.com/us/app/localdevvpn/id6755608044)을 설치하고 연결하세요(기본 터널 IP `10.7.0.1`).

## 4. 이동

Wi‑Fi 상태에서 핀을 놓고 **이동**. 그 다음부터는 조이스틱·경로·GPX가 모두 동작하고, 셀룰러에서도 세션이 유지됩니다.
