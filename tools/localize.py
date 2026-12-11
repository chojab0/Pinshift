#!/usr/bin/env python3
# PinShift UI 한국어화: 정확히 일치하는 문자열만 바꾸고, 못 찾은 항목을 보고한다.
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

M = []  # (file, old, new)

def add(path, *pairs):
    for old, new in pairs:
        M.append((path, old, new))

# ---------- App / identifiers ----------
add("PinShift/Support/LocalDevVPN.swift",
    ('localdevvpn://enable?scheme=locus', 'localdevvpn://enable?scheme=pinshift'))
add("PinShift/Engine/PairingStore.swift",
    ('UTType("com.chrismack.locus.rppairing")', 'UTType("com.chojab0.pinshift.rppairing")'))
add("PinShift/Engine/PairOnDeviceService.swift",
    ('let name = "Locus"', 'let name = "PinShift"'),
    ('?? "Locus",', '?? "PinShift",'))

# ---------- Engine: 상태 / 이동 방식 ----------
add("PinShift/Engine/SpoofSession.swift",
    ('case .walk: return "Walk"', 'case .walk: return "도보"'),
    ('case .run: return "Run"', 'case .run: return "달리기"'),
    ('case .cycle: return "Cycle"', 'case .cycle: return "자전거"'),
    ('case .drive: return "Drive"', 'case .drive: return "자동차"'),
    ('case .idle: return "Not Spoofing"', 'case .idle: return "위치 변경 꺼짐"'),
    ('case .connecting: return "Starting…"', 'case .connecting: return "시작 중…"'),
    ('case .active: return "Spoofing"', 'case .active: return "위치 변경 중"'),
    ('case .reconnecting: return "Reconnecting…"', 'case .reconnecting: return "다시 연결 중…"'),
    ('case .dropped: return "Interrupted"', 'case .dropped: return "중단됨"'),
    ('lastError = "Import an RPPairing file in Settings first."',
     'lastError = "먼저 설정에서 RPPairing 파일을 불러와 주세요."'),
    ('lastError = "Drop a pin or teleport somewhere before using the joystick."',
     'lastError = "조이스틱을 쓰기 전에 핀을 놓거나 먼저 이동해 주세요."'),
    ('content.title = "Locus spoof dropped"', 'content.title = "PinShift 위치 변경이 끊겼어요"'))

add("PinShift/Engine/LocationEngine.swift",
    ('"Tunnel IP is invalid. Check Settings → Tunnel IP (usually 10.7.0.1)."',
     '"터널 IP가 올바르지 않아요. 설정 → 터널 IP를 확인하세요(보통 10.7.0.1)."'),
    ('"Could not read the RPPairing file. Generate one with idevice_pair in RPPairing mode."',
     '"RPPairing 파일을 읽지 못했어요. idevice_pair로 RPPairing 모드에서 다시 만들어 주세요."'),
    ('"Could not open the developer tunnel. Is LocalDevVPN connected on Wi‑Fi?"',
     '"개발자 터널을 열지 못했어요. Wi‑Fi에서 LocalDevVPN이 연결되어 있나요?"'),
    ('"Connected to the tunnel but RemoteXPC handshake failed."',
     '"터널에는 붙었지만 RemoteXPC 연결에 실패했어요."'),
    ('"Could not open Apple’s location simulation service."',
     '"Apple 위치 시뮬레이션 서비스를 열지 못했어요."'),
    ('"Failed to set simulated coordinates."', '"가상 좌표를 설정하지 못했어요."'),
    ('"Failed to clear simulated location."', '"가상 위치를 해제하지 못했어요."'),
    ('"No active simulation session."', '"진행 중인 시뮬레이션 세션이 없어요."'))

add("PinShift/Engine/RouteBuilder.swift",
    ('domain: "Locus", code: 1, userInfo: [NSLocalizedDescriptionKey: "No route found"]',
     'domain: "PinShift", code: 1, userInfo: [NSLocalizedDescriptionKey: "경로를 찾지 못했어요"]'),
    ('domain: "Locus", code: 2, userInfo: [NSLocalizedDescriptionKey: "No track points found in GPX"]',
     'domain: "PinShift", code: 2, userInfo: [NSLocalizedDescriptionKey: "GPX에 경로 점이 없어요"]'),
    ('name: String = "Locus Route"', 'name: String = "PinShift Route"'),
    ('creator="Locus"', 'creator="PinShift"'))

add("PinShift/Engine/PairOnDeviceService.swift",
    ('title: "Locus connected"', 'title: "PinShift 연결됨"'),
    ('body: "Generating pairing code…"', 'body: "페어링 코드를 만드는 중…"'),
    ('title: "Locus paired"', 'title: "PinShift 페어링 완료"'),
    ('body: "RPPairing is ready. Connect LocalDevVPN, then teleport."',
     'body: "RPPairing 준비 완료. LocalDevVPN을 연결하고 위치를 바꿔 보세요."'),
    ('content.title = "Locus pairing code"', 'content.title = "PinShift 페어링 코드"'),
    ('message = "Unknown pairing error (\\(err.pointee.code))"',
     'message = "알 수 없는 페어링 오류 (\\(err.pointee.code))"'),
    ('"Pairing finished but no pairing file was returned."',
     '"페어링은 끝났지만 페어링 파일이 돌아오지 않았어요."'),
    ('message = "Failed to write pairing file"', 'message = "페어링 파일을 저장하지 못했어요"'))

add("PinShift/Engine/PairingStore.swift",
    ('"Clipboard is empty. Copy your RPPairing plist text (or the file), then try Paste again."',
     '"클립보드가 비어 있어요. RPPairing plist 내용(또는 파일)을 복사한 뒤 다시 붙여넣어 주세요."'),
    ('"That doesn’t look like an RPPairing plist. Copy the full pairing file contents and try again."',
     '"RPPairing plist가 아닌 것 같아요. 페어링 파일 전체 내용을 복사해 다시 시도해 주세요."'))

# ---------- App ----------
add("PinShift/App/PinShiftApp.swift",
    ('Notification.Name("locusImportGPX")', 'Notification.Name("pinshiftImportGPX")'))

# ---------- Setup flow ----------
add("PinShift/Features/Setup/SetupFlowView.swift",
    ('.accessibilityLabel("Step \\(step.rawValue + 1) of \\(Step.allCases.count)")',
     '.accessibilityLabel("\\(step.rawValue + 1) / \\(Step.allCases.count) 단계")'),
    ('Text("Locus")\n                        .font(.system(size: 48', 'Text("PinShift")\n                        .font(.system(size: 48'),
    ('"Teleport your location.\\nNo computer required."', '"원하는 곳으로 위치를 옮기세요.\\n컴퓨터 없이 아이폰만으로."'),
    ('Text("A short setup — about two minutes.")', 'Text("설정은 2분이면 끝나요.")'),
    ('primaryButton("Get started")', 'primaryButton("시작하기")'),
    ('Text("Connect this iPhone")', 'Text("이 아이폰 연결하기")'),
    ('"Locus needs a one-time pairing so it can set your location. You’ll confirm a short code in Settings."',
     '"PinShift가 위치를 바꾸려면 한 번만 페어링하면 돼요. 설정 앱에서 짧은 코드만 확인하면 끝납니다."'),
    ('"Import a pairing file from your computer — Locus uses it to set your location securely on this device."',
     '"컴퓨터에서 만든 페어링 파일을 불러오면 이 기기에서 안전하게 위치를 바꿀 수 있어요."'),
    ('primaryButton("Import pairing file")', 'primaryButton("페어링 파일 불러오기")'),
    ('Text("Paste from clipboard")', 'Text("클립보드에서 붙여넣기")'),
    ('stepRow(1, "On a Mac, run idevice_pair and create an RPPairing file.")',
     'stepRow(1, "맥에서 idevice_pair를 실행해 RPPairing 파일을 만드세요.")'),
    ('stepRow(2, "AirDrop / Share into Locus, or copy the plist text.")',
     'stepRow(2, "AirDrop으로 PinShift에 보내거나 plist 내용을 복사하세요.")'),
    ('stepRow(3, "Tap Import, or Paste from clipboard if the picker doesn’t work (LiveContainer).")',
     'stepRow(3, "불러오기를 누르세요. 파일 선택이 안 되면(LiveContainer) 클립보드 붙여넣기를 쓰세요.")'),
    ('Text(localDevVPNInstalled ? "Connect LocalDevVPN" : "One more app")',
     'Text(localDevVPNInstalled ? "LocalDevVPN 연결하기" : "앱 하나만 더")'),
    ('? "LocalDevVPN is installed. Open it to turn on the private tunnel Locus needs, then come back here."',
     '? "LocalDevVPN이 설치되어 있어요. 열어서 전용 터널을 켜고 다시 돌아오세요."'),
    (': "LocalDevVPN creates a private tunnel Locus uses to talk to your phone’s location system. Install it, turn it on, then you’re ready to teleport."',
     ': "LocalDevVPN은 아이폰 위치 시스템과 통신할 전용 터널을 만들어요. 설치하고 켜면 바로 위치를 바꿀 수 있어요."'),
    ('title: "Installed", detail: "LocalDevVPN is on this iPhone."',
     'title: "설치됨", detail: "이 아이폰에 LocalDevVPN이 있어요."'),
    ('title: "Connect", detail: "Tap below to open it and start the tunnel. You’ll bounce back to Locus."',
     'title: "연결", detail: "아래 버튼으로 열어 터널을 켜세요. 끝나면 PinShift로 돌아옵니다."'),
    ('title: "Install", detail: "Get LocalDevVPN from the App Store."',
     'title: "설치", detail: "App Store에서 LocalDevVPN을 받으세요."'),
    ('title: "Connect", detail: "Open it and turn the VPN on. Leave the default IP alone."',
     'title: "연결", detail: "열어서 VPN을 켜세요. 기본 IP는 그대로 두면 됩니다."'),
    ('title: "First teleport on Wi‑Fi", detail: "Start your first teleport while on Wi‑Fi. After that, it can keep working on cellular."',
     'title: "첫 이동은 Wi‑Fi에서", detail: "첫 위치 변경은 Wi‑Fi에서 시작하세요. 그 뒤로는 셀룰러에서도 유지됩니다."'),
    ('Text(localDevVPNInstalled ? "Open LocalDevVPN" : "Get LocalDevVPN")',
     'Text(localDevVPNInstalled ? "LocalDevVPN 열기" : "LocalDevVPN 받기")'),
    ('primaryButton("I’ve connected it — continue")', 'primaryButton("연결했어요 — 계속")'))

# ---------- Map root ----------
add("PinShift/Features/Map/RootView.swift",
    ('.alert("Locus", isPresented: Binding(', '.alert("PinShift", isPresented: Binding('),
    ('Button("OK", role: .cancel)', 'Button("확인", role: .cancel)'),
    ('return .status("Connecting…")', 'return .status("연결 중…")'),
    ('return .status("Spoofing")', 'return .status("위치 변경 중")'),
    ('return .status("Reconnecting…")', 'return .status("다시 연결 중…")'),
    ('return .status(reason.isEmpty ? "Disconnected" : "Disconnected — \\(reason)")',
     'return .status(reason.isEmpty ? "연결 끊김" : "연결 끊김 — \\(reason)")'),
    ('case .notSpoofing: return "Not Spoofing"', 'case .notSpoofing: return "위치 변경 꺼짐"'),
    ('case .connectVPN: return "Connect LocalDevVPN"', 'case .connectVPN: return "LocalDevVPN 연결 필요"'),
    ('session.lastError = "Tap the map to drop a pin first."', 'session.lastError = "먼저 지도를 탭해 핀을 놓아 주세요."'),
    ('Text("Stop")', 'Text("정지")'),
    ('Text("Teleport")', 'Text("이동")'),
    ('Text(session.joystickActive ? "On" : "Joy")', 'Text(session.joystickActive ? "켜짐" : "조이스틱")'))

# ---------- Map home ----------
add("PinShift/Features/Map/MapHomeView.swift",
    ('Annotation("Spoof", coordinate: sim)', 'Annotation("가상 위치", coordinate: sim)'),
    ('TextField("Search places", text: $searchText)', 'TextField("장소 검색", text: $searchText)'),
    ('.accessibilityLabel("Clear and dismiss keyboard")', '.accessibilityLabel("입력 지우고 키보드 닫기")'),
    ('Button("Done") {', 'Button("완료") {'),
    ('.accessibilityLabel("Current location")', '.accessibilityLabel("현재 위치")'),
    ('session.lastError = "Set a route start and end."', 'session.lastError = "경로의 시작과 끝을 지정해 주세요."'),
    ('session.lastError = "Build or draw a route first."', 'session.lastError = "먼저 경로를 만들거나 그려 주세요."'),
    ('session.lastError = "Nothing to export."', 'session.lastError = "내보낼 경로가 없어요."'),
    ('appendingPathComponent("Locus-Route.gpx")', 'appendingPathComponent("PinShift-Route.gpx")'))

# ---------- Pin / joystick ----------
add("PinShift/Features/Map/MapDropPin.swift",
    ('Label("Remove Pin", systemImage: "trash.fill")', 'Label("핀 삭제", systemImage: "trash.fill")'),
    ('.accessibilityLabel(selected ? "Selected pin" : "Map pin")', '.accessibilityLabel(selected ? "선택한 핀" : "지도 핀")'),
    ('.accessibilityHint("Tap to show remove. Touch and hold to drag.")', '.accessibilityHint("탭하면 삭제 버튼이, 길게 누르면 끌 수 있어요.")'))

add("PinShift/Features/Joystick/JoystickPad.swift",
    ('.accessibilityLabel("Movement joystick")', '.accessibilityLabel("이동 조이스틱")'))

# ---------- Route sheet ----------
add("PinShift/Features/Routes/RoutePlannerSheet.swift",
    ('Section("Road route")', 'Section("도로 경로")'),
    ('Button("Use current pin / spoof as start")', 'Button("현재 핀/가상 위치를 시작점으로")'),
    ('Button("Use current pin as end")', 'Button("현재 핀을 도착점으로")'),
    ('LabeledContent("Start")', 'LabeledContent("시작")'),
    ('LabeledContent("End")', 'LabeledContent("도착")'),
    ('Label("Build walk/drive route on roads", systemImage: "road.lanes")', 'Label("도로 따라 걷기/차 경로 만들기", systemImage: "road.lanes")'),
    ('Section("Play / draw / GPX")', 'Section("재생 / 그리기 / GPX")'),
    ('Label("Use drawn path from map", systemImage: "pencil.tip")', 'Label("지도에 그린 경로 사용", systemImage: "pencil.tip")'),
    ('Label("Follow route", systemImage: "play.fill")', 'Label("경로 따라가기", systemImage: "play.fill")'),
    ('Label("Import GPX", systemImage: "square.and.arrow.down")', 'Label("GPX 불러오기", systemImage: "square.and.arrow.down")'),
    ('Label("Export GPX", systemImage: "square.and.arrow.up")', 'Label("GPX 내보내기", systemImage: "square.and.arrow.up")'),
    ('Text("Routes follow Apple Maps roads/footpaths for the selected travel mode. Speed gets light random variation so motion looks less robotic.")',
     'Text("경로는 선택한 이동 방식에 맞춰 Apple 지도 도로·보도를 따라갑니다. 속도에 약간씩 변화를 줘서 로봇처럼 보이지 않게 해요.")'),
    ('.navigationTitle("Routes")', '.navigationTitle("경로")'),
    ('Button("Done") { dismiss() }', 'Button("완료") { dismiss() }'))

# ---------- Settings & places ----------
add("PinShift/Features/Settings/SettingsView.swift",
    ('Text(pairing.hasPairingFile ? "RPPairing file installed" : "No pairing file")',
     'Text(pairing.hasPairingFile ? "RPPairing 파일 있음" : "페어링 파일 없음")'),
    ('Label("Pair on this iPhone", systemImage: "iphone.gen3.radiowaves.left.and.right")',
     'Label("이 아이폰에서 페어링", systemImage: "iphone.gen3.radiowaves.left.and.right")'),
    ('Button("Import RPPairing file…")', 'Button("RPPairing 파일 불러오기…")'),
    ('Button("Paste RPPairing from clipboard")', 'Button("클립보드에서 RPPairing 붙여넣기")'),
    ('Button("Remove pairing file", role: .destructive)', 'Button("페어링 파일 삭제", role: .destructive)'),
    ('Text("Developer pairing")', 'Text("개발자 페어링")'),
    ('? "On iOS 27, use Pair on this iPhone — no computer. Locus advertises a pairable host; confirm the 6-digit code under Settings › Privacy & Security › Developer Mode › Pair with Host. On older iOS, import an RPPairing file from idevice_pair (not a SideStore lockdown .mobiledevicepairing). LiveContainer: enable Fix File Picker on Locus, or use Paste / Share → LiveContainer → Locus."',
     '? "iOS 27에서는 \'이 아이폰에서 페어링\'을 쓰면 컴퓨터가 필요 없어요. PinShift가 페어링 가능한 호스트를 알리고, 설정 › 개인정보 보호 및 보안 › 개발자 모드 › Pair with Host에서 6자리 코드를 확인하면 됩니다. 그보다 낮은 iOS에서는 idevice_pair로 만든 RPPairing 파일을 불러오세요(SideStore의 .mobiledevicepairing 아님). LiveContainer에서는 파일 선택기 고치기를 켜거나 붙여넣기, 공유 → LiveContainer → PinShift를 쓰세요."'),
    (': "Import an RPPairing file from idevice_pair (not a SideStore lockdown .mobiledevicepairing). If the file picker fails (common in LiveContainer), enable Fix File Picker on the app, share the file into LiveContainer → Locus, or copy the plist and use Paste."',
     ': "idevice_pair로 만든 RPPairing 파일을 불러오세요(SideStore의 .mobiledevicepairing 아님). 파일 선택기가 안 되면(LiveContainer에서 흔함) 앱에서 파일 선택기 고치기를 켜거나, LiveContainer → PinShift로 파일을 공유하거나, plist를 복사해 붙여넣기를 쓰세요."'),
    ('TextField("Device tunnel IP", text: $tunnelIP)', 'TextField("터널 IP", text: $tunnelIP)'),
    ('LabeledContent("Status")', 'LabeledContent("상태")'),
    ('Text(LocalDevVPN.isConnected ? "Connected" : "Not connected")', 'Text(LocalDevVPN.isConnected ? "연결됨" : "연결 안 됨")'),
    ('Button("Save tunnel IP")', 'Button("터널 IP 저장")'),
    ('localDevVPNInstalled ? "Open LocalDevVPN" : "Get LocalDevVPN (App Store)"',
     'localDevVPNInstalled ? "LocalDevVPN 열기" : "LocalDevVPN 받기 (App Store)"'),
    ('Text("Tunnel")', 'Text("터널")'),
    ('Text("Connect LocalDevVPN before teleporting. Default tunnel IP is 10.7.0.1. Start a spoof on Wi‑Fi first; it can keep working on cellular afterward.")',
     'Text("이동하기 전에 LocalDevVPN을 연결하세요. 기본 터널 IP는 10.7.0.1이에요. 첫 위치 변경은 Wi‑Fi에서 시작하면 그 뒤로는 셀룰러에서도 유지됩니다.")'),
    ('Section("Privacy")', 'Section("개인정보")'),
    ('Text("Fully on-device. Favorites and recents stay in UserDefaults. No analytics, no accounts, nothing uploaded.")',
     'Text("모든 처리는 기기 안에서만 해요. 즐겨찾기와 최근 기록은 기기에만 저장되고, 분석 도구도 계정도 없으며 아무것도 전송하지 않습니다.")'),
    ('Section("About")', 'Section("정보")'),
    ('LabeledContent("Version", value: appVersion)', 'LabeledContent("버전", value: appVersion)'),
    ('LabeledContent("Engine", value: "idevice DVT location simulation")', 'LabeledContent("엔진", value: "idevice DVT 위치 시뮬레이션")'),
    ('Text("Locus is free and open source (MIT). Location injection uses the MIT-licensed idevice FFI.")',
     'Text("PinShift는 Locus(MIT)를 바탕으로 만든 무료 오픈소스 앱이에요. 위치 주입에는 MIT 라이선스인 idevice FFI를 씁니다.")'),
    ('Text("locus, n. — a place. From the Latin for where you are.")',
     'Text("pinshift, n. — 핀을 옮겨 자리를 바꾸는 일.")'),
    ('.navigationTitle("Settings")', '.navigationTitle("설정")'),
    ('Button("Done") {\n                        TunnelConfig.setTargetIP(tunnelIP)', 'Button("완료") {\n                        TunnelConfig.setTargetIP(tunnelIP)'),
    ('Section("Favorites")', 'Section("즐겨찾기")'),
    ('Text("Star a pin from the map to save it.")', 'Text("지도에서 핀의 별을 눌러 저장하세요.")'),
    ('Label("Delete", systemImage: "trash.fill")', 'Label("삭제", systemImage: "trash.fill")'),
    ('Label("Rename", systemImage: "pencil")', 'Label("이름 변경", systemImage: "pencil")'),
    ('Section("Recents")', 'Section("최근")'),
    ('Text("Teleports show up here.")', 'Text("이동한 곳이 여기에 쌓입니다.")'),
    ('.navigationTitle("Places")', '.navigationTitle("장소")'),
    ('Button("Done") { dismiss() }', 'Button("완료") { dismiss() }'),
    ('.alert("Rename Favorite", isPresented: Binding(', '.alert("즐겨찾기 이름 변경", isPresented: Binding('),
    ('TextField("Name", text: $renameText)', 'TextField("이름", text: $renameText)'),
    ('Button("Cancel", role: .cancel) {', 'Button("취소", role: .cancel) {'),
    ('Button("Save") {', 'Button("저장") {'),
    ('Text("Choose a name you’ll recognize later.")', 'Text("나중에 알아볼 수 있는 이름으로 지어 주세요.")'))

# ---------- Pair on device ----------
add("PinShift/Features/Settings/PairOnDeviceView.swift",
    ('.navigationTitle("Pair on this iPhone")', '.navigationTitle("이 아이폰에서 페어링")'),
    ('Button("Close") {', 'Button("닫기") {'),
    ('Text("No computer needed")', 'Text("컴퓨터 필요 없음")'),
    ('Text("Locus advertises a pairable host. iOS connects from Developer Mode, then Locus shows a 6-digit code for you to type.")',
     'Text("PinShift가 페어링 가능한 호스트를 알려요. 개발자 모드에서 연결하면 PinShift가 6자리 코드를 보여 줍니다.")'),
    ('Text("Follow these steps")', 'Text("이 순서대로 하세요")'),
    ('Text("Keep Locus open. You’ll leave briefly for Settings, then come back with a code.")',
     'Text("PinShift를 켜 둔 채로 설정에 잠깐 다녀오세요. 코드를 받아 돌아오면 됩니다.")'),
    ('step(1, "Tap Start pairing and allow Local Network + Location when asked.")',
     'step(1, "페어링 시작을 누르고, 묻는 항목에서 로컬 네트워크와 위치를 허용하세요.")'),
    ('step(2, "Allow notifications — the code can appear as a banner over Settings.")',
     'step(2, "알림도 허용하세요. 설정 화면 위로 코드가 배너로 떠요.")'),
    ('step(3, "Open Settings › Privacy & Security › Developer Mode › Pair with Locus → Pair.")',
     'step(3, "설정 › 개인정보 보호 및 보안 › 개발자 모드 › Pair with PinShift → 페어링을 여세요.")'),
    ('step(4, "Enter your unlock passcode first. On the next prompt, type Locus’s 6-digit code.")',
     'step(4, "먼저 잠금 해제 암호를 입력하세요. 다음 창에서 PinShift의 6자리 코드를 입력합니다.")'),
    ('Label("If the code isn’t here yet", systemImage: "lightbulb.fill")',
     'Label("코드가 아직 안 보인다면", systemImage: "lightbulb.fill")'),
    ('Text("Keep the app listening while you confirm in Developer Mode. Don’t force-quit. If “Pair with Locus” vanishes, stop/start pairing and reopen Developer Mode.")',
     'Text("개발자 모드에서 확인하는 동안 앱을 계속 켜 두세요. 강제 종료하지 마세요. \'Pair with PinShift\'가 사라지면 페어링을 껐다 켜고 개발자 모드를 다시 여세요.")'),
    ('Label("Ready when you are", systemImage: "antenna.radiowaves.left.and.right")',
     'Label("준비됐어요", systemImage: "antenna.radiowaves.left.and.right")'),
    ('Text("Waiting for Settings…")', 'Text("설정 앱을 기다리는 중…")'),
    ('Text("In Developer Mode tap Pair with Locus → Pair.")', 'Text("개발자 모드에서 Pair with PinShift → 페어링을 누르세요.")'),
    ('Text("iPhone connected")', 'Text("아이폰 연결됨")'),
    ('Text("Generating your 6-digit code…")', 'Text("6자리 코드를 만드는 중…")'),
    ('Text("Enter this code in Settings")', 'Text("이 코드를 설정 앱에 입력하세요")'),
    ('Text("Second prompt only — after your unlock passcode.")', 'Text("잠금 해제 암호 다음, 두 번째 창에서만 입력하세요.")'),
    ('Text("Paired")', 'Text("페어링 완료")'),
    ('? "Next we’ll set up LocalDevVPN."', '? "다음은 LocalDevVPN 설정이에요."'),
    (': "RPPairing file saved. Connect LocalDevVPN, then teleport."', ': "RPPairing 파일을 저장했어요. LocalDevVPN을 연결하고 위치를 바꿔 보세요."'),
    ('Text("Pairing failed")', 'Text("페어링 실패")'),
    ('Text(host.phase == .idle ? "Start pairing" : "Try again")', 'Text(host.phase == .idle ? "페어링 시작" : "다시 시도")'),
    ('Text(mode == .embedded ? "Continue" : "Done")', 'Text(mode == .embedded ? "계속" : "완료")'),
    ('case .awaitingPIN: return "Type the code above into the second Settings prompt."',
     'case .awaitingPIN: return "위 코드를 설정 앱의 두 번째 창에 입력하세요."'),
    ('case .deviceConnected: return "Connected — code coming next."', 'case .deviceConnected: return "연결됨 — 곧 코드가 나옵니다."'),
    ('default: return "Waiting for iOS to connect… don’t force-quit Locus."', 'default: return "iOS 연결을 기다리는 중… PinShift를 강제 종료하지 마세요."'))

# ---------- Easter egg ----------
add("PinShift/Features/Settings/EasterEggView.swift",
    ('Text("close enough")', 'Text("거의 맞음")'))

def main():
    misses = []
    changed = 0
    for path, old, new in M:
        p = ROOT / path
        text = p.read_text(encoding="utf-8")
        n = text.count(old)
        if n == 0:
            misses.append((path, old))
            continue
        text = text.replace(old, new)
        p.write_text(text, encoding="utf-8")
        changed += n
    print(f"replaced occurrences: {changed}")
    print(f"misses: {len(misses)}")
    for path, old in misses:
        print(f"  MISS {path}: {old[:90]}")
    return 1 if misses else 0

sys.exit(main())
