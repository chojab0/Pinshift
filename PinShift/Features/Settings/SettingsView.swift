import SwiftUI
import UniformTypeIdentifiers

struct SettingsView: View {
    @EnvironmentObject private var pairing: PairingStore
    @EnvironmentObject private var session: SpoofSession
    @Environment(\.dismiss) private var dismiss

    @State private var showImporter = false
    @State private var showPairOnDevice = false
    @State private var showNameEasterEgg = false
    @State private var tunnelIP = TunnelConfig.targetIP
    @State private var localDevVPNInstalled = LocalDevVPN.isInstalled
    @Environment(\.scenePhase) private var scenePhase

    private var supportsOnDevicePairing: Bool {
        if #available(iOS 27.0, *) { return true }
        return false
    }

    private var appVersion: String {
        let short = Bundle.main.infoDictionary?["CFBundleShortVersionString"] as? String ?? "—"
        let build = Bundle.main.infoDictionary?["CFBundleVersion"] as? String ?? ""
        return build.isEmpty ? short : "\(short) (\(build))"
    }

    var body: some View {
        NavigationStack {
            List {
                Section {
                    Label {
                        Text(pairing.hasPairingFile ? "RPPairing 파일 있음" : "페어링 파일 없음")
                    } icon: {
                        Image(systemName: pairing.hasPairingFile ? "checkmark.seal.fill" : "exclamationmark.triangle.fill")
                            .foregroundStyle(pairing.hasPairingFile ? PinShiftTheme.statusGood : PinShiftTheme.statusWarn)
                    }

                    if supportsOnDevicePairing {
                        Button {
                            showPairOnDevice = true
                        } label: {
                            Label("이 아이폰에서 페어링", systemImage: "iphone.gen3.radiowaves.left.and.right")
                        }
                    }

                    Button("RPPairing 파일 불러오기…") { showImporter = true }
                    Button("클립보드에서 RPPairing 붙여넣기") {
                        do {
                            try pairing.importPairingFromClipboard()
                        } catch {
                            session.lastError = error.localizedDescription
                        }
                    }
                    if pairing.hasPairingFile {
                        Button("페어링 파일 삭제", role: .destructive) {
                            try? pairing.removePairing()
                        }
                    }
                } header: {
                    Text("개발자 페어링")
                } footer: {
                    Text(supportsOnDevicePairing
                         ? "iOS 27에서는 '이 아이폰에서 페어링'을 쓰면 컴퓨터가 필요 없어요. PinShift가 페어링 가능한 호스트를 알리고, 설정 › 개인정보 보호 및 보안 › 개발자 모드 › Pair with Host에서 6자리 코드를 확인하면 됩니다. 그보다 낮은 iOS에서는 idevice_pair로 만든 RPPairing 파일을 불러오세요(SideStore의 .mobiledevicepairing 아님). LiveContainer에서는 파일 선택기 고치기를 켜거나 붙여넣기, 공유 → LiveContainer → PinShift를 쓰세요."
                         : "idevice_pair로 만든 RPPairing 파일을 불러오세요(SideStore의 .mobiledevicepairing 아님). 파일 선택기가 안 되면(LiveContainer에서 흔함) 앱에서 파일 선택기 고치기를 켜거나, LiveContainer → PinShift로 파일을 공유하거나, plist를 복사해 붙여넣기를 쓰세요.")
                }

                Section {
                    TextField("터널 IP", text: $tunnelIP)
                        .textInputAutocapitalization(.never)
                        .autocorrectionDisabled()
                        .onSubmit {
                            TunnelConfig.setTargetIP(tunnelIP)
                        }
                    LabeledContent("상태") {
                        Text(LocalDevVPN.isConnected ? "연결됨" : "연결 안 됨")
                            .foregroundStyle(LocalDevVPN.isConnected ? PinShiftTheme.statusGood : PinShiftTheme.statusWarn)
                    }
                    Button("터널 IP 저장") {
                        TunnelConfig.setTargetIP(tunnelIP)
                    }
                    Button {
                        if localDevVPNInstalled {
                            LocalDevVPN.openInstalled()
                        } else {
                            LocalDevVPN.openAppStore()
                        }
                    } label: {
                        Label(
                            localDevVPNInstalled ? "LocalDevVPN 열기" : "LocalDevVPN 받기 (App Store)",
                            systemImage: localDevVPNInstalled ? "lock.shield.fill" : "arrow.down.app.fill"
                        )
                    }
                } header: {
                    Text("터널")
                } footer: {
                    Text("이동하기 전에 LocalDevVPN을 연결하세요. 기본 터널 IP는 10.7.0.1이에요. 첫 위치 변경은 Wi‑Fi에서 시작하면 그 뒤로는 셀룰러에서도 유지됩니다.")
                }

                Section("개인정보") {
                    Text("모든 처리는 기기 안에서만 해요. 즐겨찾기와 최근 기록은 기기에만 저장되고, 분석 도구도 계정도 없으며 아무것도 전송하지 않습니다.")
                        .font(.footnote)
                        .foregroundStyle(.secondary)
                }

                Section("정보") {
                    LabeledContent("버전", value: appVersion)
                    LabeledContent("엔진", value: "idevice DVT 위치 시뮬레이션")
                    Text("PinShift는 Locus(MIT)를 바탕으로 만든 무료 오픈소스 앱이에요. 위치 주입에는 MIT 라이선스인 idevice FFI를 씁니다.")
                        .font(.footnote)
                        .foregroundStyle(.secondary)
                }

                Section {
                    Button {
                        showNameEasterEgg = true
                    } label: {
                        Text("pinshift, n. — 핀을 옮겨 자리를 바꾸는 일.")
                            .font(.footnote.italic())
                            .foregroundStyle(.secondary)
                            .multilineTextAlignment(.center)
                            .frame(maxWidth: .infinity)
                            .padding(.vertical, 4)
                    }
                    .buttonStyle(.plain)
                    .listRowBackground(Color.clear)
                    .listRowSeparator(.hidden)
                }
            }
            .navigationTitle("설정")
            .toolbar {
                ToolbarItem(placement: .cancellationAction) {
                    Button("완료") {
                        TunnelConfig.setTargetIP(tunnelIP)
                        dismiss()
                    }
                }
            }
            .sheet(isPresented: $showImporter) {
            PairingDocumentPicker(
                onPick: { url in
                    showImporter = false
                    do {
                        try pairing.importPairing(from: url)
                    } catch {
                        session.lastError = error.localizedDescription
                    }
                },
                onCancel: { showImporter = false }
            )
            .ignoresSafeArea()
        }
            .sheet(isPresented: $showPairOnDevice) {
                PairOnDeviceView()
                    .environmentObject(pairing)
            }
            .fullScreenCover(isPresented: $showNameEasterEgg) {
                EasterEggView()
            }
            .onAppear {
                localDevVPNInstalled = LocalDevVPN.isInstalled
            }
            .onChange(of: scenePhase) { _, phase in
                if phase == .active {
                    localDevVPNInstalled = LocalDevVPN.isInstalled
                }
            }
        }
    }
}

struct PlacesView: View {
    @EnvironmentObject private var session: SpoofSession
    @EnvironmentObject private var pairing: PairingStore
    @Environment(\.dismiss) private var dismiss

    @State private var placeToRename: SavedPlace?
    @State private var renameText = ""

    var body: some View {
        NavigationStack {
            List {
                Section("즐겨찾기") {
                    if session.favorites.isEmpty {
                        Text("지도에서 핀의 별을 눌러 저장하세요.")
                            .foregroundStyle(.secondary)
                    }
                    ForEach(session.favorites) { place in
                        placeButton(place)
                            .swipeActions(edge: .trailing, allowsFullSwipe: true) {
                                Button(role: .destructive) {
                                    session.removeFavorite(place)
                                } label: {
                                    Label("삭제", systemImage: "trash.fill")
                                }
                                Button {
                                    placeToRename = place
                                    renameText = place.name
                                } label: {
                                    Label("이름 변경", systemImage: "pencil")
                                }
                                .tint(.gray)
                            }
                    }
                }

                Section("최근") {
                    if session.recents.isEmpty {
                        Text("이동한 곳이 여기에 쌓입니다.")
                            .foregroundStyle(.secondary)
                    }
                    ForEach(session.recents) { place in
                        placeButton(place)
                            .swipeActions(edge: .trailing, allowsFullSwipe: true) {
                                Button(role: .destructive) {
                                    session.removeRecent(place)
                                } label: {
                                    Label("삭제", systemImage: "trash.fill")
                                }
                            }
                    }
                }
            }
            .navigationTitle("장소")
            .toolbar {
                ToolbarItem(placement: .cancellationAction) {
                    Button("완료") { dismiss() }
                }
            }
            .alert("즐겨찾기 이름 변경", isPresented: Binding(
                get: { placeToRename != nil },
                set: { if !$0 { placeToRename = nil } }
            )) {
                TextField("이름", text: $renameText)
                Button("취소", role: .cancel) {
                    placeToRename = nil
                }
                Button("저장") {
                    if let place = placeToRename {
                        session.renameFavorite(place, to: renameText)
                    }
                    placeToRename = nil
                }
            } message: {
                Text("나중에 알아볼 수 있는 이름으로 지어 주세요.")
            }
        }
    }

    private func placeButton(_ place: SavedPlace) -> some View {
        Button {
            session.teleport(to: place.coordinate, pairing: pairing)
            dismiss()
        } label: {
            VStack(alignment: .leading, spacing: 2) {
                Text(place.name).foregroundStyle(.primary)
                Text(String(format: "%.5f, %.5f", place.latitude, place.longitude))
                    .font(.caption.monospaced())
                    .foregroundStyle(.secondary)
            }
        }
    }
}
