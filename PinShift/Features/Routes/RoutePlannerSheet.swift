import CoreLocation
import SwiftUI

struct RoutePlannerSheet: View {
    @Binding var start: CLLocationCoordinate2D?
    @Binding var end: CLLocationCoordinate2D?
    @Binding var isRouting: Bool
    var onBuild: () -> Void
    var onPlay: () -> Void
    var onImportGPX: () -> Void
    var onExportGPX: () -> Void
    var onUseDrawn: () -> Void

    @EnvironmentObject private var session: SpoofSession
    @Environment(\.dismiss) private var dismiss

    var body: some View {
        NavigationStack {
            List {
                Section("도로 경로") {
                    Button("현재 핀/가상 위치를 시작점으로") {
                        start = session.simulated ?? session.pin
                    }
                    Button("현재 핀을 도착점으로") {
                        end = session.pin
                    }
                    LabeledContent("시작") {
                        Text(coordText(start)).font(.caption.monospaced())
                    }
                    LabeledContent("도착") {
                        Text(coordText(end)).font(.caption.monospaced())
                    }
                    Button {
                        onBuild()
                    } label: {
                        if isRouting {
                            ProgressView()
                        } else {
                            Label("도로 따라 걷기/차 경로 만들기", systemImage: "road.lanes")
                        }
                    }
                    .disabled(isRouting)
                }

                Section("재생 / 그리기 / GPX") {
                    Button {
                        onUseDrawn()
                    } label: {
                        Label("지도에 그린 경로 사용", systemImage: "pencil.tip")
                    }
                    Button(action: onPlay) {
                        Label("경로 따라가기", systemImage: "play.fill")
                    }
                    Button(action: onImportGPX) {
                        Label("GPX 불러오기", systemImage: "square.and.arrow.down")
                    }
                    Button(action: onExportGPX) {
                        Label("GPX 내보내기", systemImage: "square.and.arrow.up")
                    }
                }

                Section {
                    Text("경로는 선택한 이동 방식에 맞춰 Apple 지도 도로·보도를 따라갑니다. 속도에 약간씩 변화를 줘서 로봇처럼 보이지 않게 해요.")
                        .font(.footnote)
                        .foregroundStyle(.secondary)
                }
            }
            .navigationTitle("경로")
            .toolbar {
                ToolbarItem(placement: .cancellationAction) {
                    Button("완료") { dismiss() }
                }
            }
        }
    }

    private func coordText(_ c: CLLocationCoordinate2D?) -> String {
        guard let c else { return "—" }
        return String(format: "%.5f, %.5f", c.latitude, c.longitude)
    }
}
