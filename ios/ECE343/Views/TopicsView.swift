import SwiftUI

/// Units, each with its topics underneath. A unit opens to everything in it; a topic opens to just that topic.
struct TopicsView: View {
    private let store = ContentStore.shared

    var body: some View {
        List {
            ForEach(store.units) { unit in
                Section {
                    NavigationLink(value: unit) { UnitRow(unit: unit) }
                    ForEach(store.topics(in: unit)) { topic in
                        NavigationLink(value: topic) { TopicRow(topic: topic) }
                    }
                }
            }
            let later = store.topics.filter { !$0.available }
            if !later.isEmpty {
                Section("Coming later") {
                    ForEach(later) { topic in
                        TopicRow(topic: topic).foregroundStyle(.secondary)
                    }
                }
            }
        }
        .navigationTitle("Electromagnetics")
        .navigationDestination(for: CourseUnit.self) { UnitDetailView(unit: $0) }
        .navigationDestination(for: Topic.self) { TopicDetailView(topic: $0) }
    }
}

struct UnitRow: View {
    let unit: CourseUnit

    var body: some View {
        VStack(alignment: .leading, spacing: 3) {
            Text(unit.title).font(.title3.weight(.semibold))
            Text(unit.blurb).font(.subheadline).foregroundStyle(.secondary)
            Text(summary).font(.caption).foregroundStyle(.tint)
        }
        .padding(.vertical, 4)
    }

    private var summary: String {
        let c = unit.counts
        return "\(unit.widgets.count) widgets · \(c.cards) cards · \(c.problems) problems"
    }
}

struct TopicRow: View {
    let topic: Topic

    var body: some View {
        VStack(alignment: .leading, spacing: 2) {
            Text(topic.title).font(.body)
            if topic.available {
                Text(summary).font(.caption).foregroundStyle(.secondary)
            } else {
                Text(topic.blurb).font(.caption).foregroundStyle(.secondary)
            }
        }
        .padding(.leading, 12)
        .padding(.vertical, 1)
    }

    private var summary: String {
        let c = topic.counts
        let widgets = topic.widgets.count
        return "\(widgets) widget\(widgets == 1 ? "" : "s") · \(c.cards) cards · \(c.problems) problems"
    }
}

/// Everything in a unit: its widgets arranged by topic, its reference tables, and study tools across the whole unit.
struct UnitDetailView: View {
    let unit: CourseUnit
    private let store = ContentStore.shared

    var body: some View {
        List {
            Section { Text(unit.blurb) }
            ForEach(sections) { section in
                Section(section.title) {
                    ForEach(section.widgets, id: \.self) { id in
                        NavigationLink(store.widgetTitle(id)) { WidgetScreen(id: id) }
                    }
                }
            }
            StudySection(route: unit.id, counts: unit.counts) { PracticeListView(unit: unit) }
        }
        .navigationTitle(unit.title)
    }

    private struct WidgetSection: Identifiable {
        let title: String
        let widgets: [String]
        var id: String { title }
    }

    /// One section per topic with the widgets not already shown above, then the reference tables.
    private var sections: [WidgetSection] {
        let tables = Set(unit.widgets.filter { store.widgets[$0]?.isTable == true })
        var seen = Set<String>()
        var result: [WidgetSection] = []
        for topic in store.topics(in: unit) {
            let ids = topic.widgets.filter { !tables.contains($0) && seen.insert($0).inserted }
            if !ids.isEmpty { result.append(WidgetSection(title: topic.title, widgets: ids)) }
        }
        let rest = unit.widgets.filter { !tables.contains($0) && seen.insert($0).inserted }
        if !rest.isEmpty { result.append(WidgetSection(title: "More", widgets: rest)) }
        if !tables.isEmpty { result.append(WidgetSection(title: "Reference", widgets: unit.widgets.filter { tables.contains($0) })) }
        return result
    }
}

struct TopicDetailView: View {
    let topic: Topic
    private let store = ContentStore.shared

    var body: some View {
        List {
            Section { Text(topic.blurb) }
            if let unit = store.unit(of: topic.id) {
                Section {
                    NavigationLink(value: unit) {
                        LabeledContent("Part of", value: unit.title)
                    }
                }
            }
            Section("Widgets") {
                ForEach(topic.widgets, id: \.self) { id in
                    NavigationLink(store.widgetTitle(id)) { WidgetScreen(id: id) }
                }
            }
            StudySection(route: topic.id, counts: topic.counts) { PracticeListView(topic: topic) }
        }
        .navigationTitle(topic.title)
    }
}

/// Flashcards, quiz, practice and glossary filtered to a topic or a whole unit.
struct StudySection<Practice: View>: View {
    let route: String
    let counts: Topic.Counts
    @ViewBuilder let practice: () -> Practice

    var body: some View {
        Section("Study") {
            NavigationLink {
                WebScreen(title: "Flashcards", route: "cards&topic=\(route)")
            } label: {
                LabeledContent("Flashcards", value: "\(counts.cards)")
            }
            NavigationLink {
                WebScreen(title: "Quiz", route: "quiz&topic=\(route)")
            } label: {
                LabeledContent("Quiz questions", value: "\(counts.quiz)")
            }
            NavigationLink {
                practice()
            } label: {
                LabeledContent("Practice problems", value: "\(counts.problems)")
            }
            NavigationLink {
                WebScreen(title: "Glossary", route: "glossary&topic=\(route)")
            } label: {
                LabeledContent("Glossary", value: "\(counts.terms)")
            }
        }
    }
}
