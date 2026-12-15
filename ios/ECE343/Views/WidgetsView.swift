import SwiftUI

/// Every widget, grouped by unit, with each unit's reference tables last.
struct WidgetsView: View {
    private let store = ContentStore.shared

    var body: some View {
        List {
            ForEach(store.units) { unit in
                if !unit.widgets.isEmpty {
                    Section(unit.title) {
                        ForEach(unit.widgets, id: \.self) { id in
                            NavigationLink(store.widgetTitle(id)) { WidgetScreen(id: id) }
                        }
                    }
                }
            }
        }
        .navigationTitle("Widgets")
    }
}
