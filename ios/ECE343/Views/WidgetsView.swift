import SwiftUI

/// The interactive widgets, grouped by unit, with the reference tables in a
/// section of their own at the end.
struct WidgetsView: View {
    private let store = ContentStore.shared

    private func isTable(_ id: String) -> Bool { store.widgets[id]?.isTable == true }

    var body: some View {
        List {
            ForEach(store.units) { unit in
                let ids = unit.widgets.filter { !isTable($0) }
                if !ids.isEmpty {
                    Section(unit.title) {
                        ForEach(ids, id: \.self) { id in
                            NavigationLink(store.widgetTitle(id)) { WidgetScreen(id: id) }
                        }
                    }
                }
            }
            let tables = store.units.flatMap { $0.widgets.filter(isTable) }
            if !tables.isEmpty {
                Section("Reference tables") {
                    ForEach(tables, id: \.self) { id in
                        NavigationLink(store.widgetTitle(id)) { WidgetScreen(id: id) }
                    }
                }
            }
        }
        .navigationTitle("Widgets")
    }
}
