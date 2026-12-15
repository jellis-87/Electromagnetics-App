import SwiftUI

/// Practice problems for one topic or unit, or for every unit with each problem under its primary topic's unit.
struct PracticeListView: View {
    /// Navigation title prefix and the topic ids to include; nil shows everything.
    private let title: String?
    private let ids: Set<String>?
    @State private var source = "all"
    private let store = ContentStore.shared

    init(topic: Topic?) {
        title = topic?.title
        ids = topic.map { Set([$0.id]) }
    }

    init(unit: CourseUnit) {
        title = unit.title
        ids = Set(unit.topics)
    }

    var body: some View {
        List {
            Section {
                Picker("Source", selection: $source) {
                    Text("All").tag("all")
                    Text("Course").tag("course")
                    Text("New").tag("original")
                }
                .pickerStyle(.segmented)
            }
            if let ids {
                Section { rows(problems { !ids.isDisjoint(with: $0.topics) }) }
            } else {
                ForEach(store.units) { unit in
                    let list = problems { unit.topics.contains($0.topics.first ?? "") }
                    if !list.isEmpty {
                        Section(unit.title) { rows(list) }
                    }
                }
            }
        }
        .navigationTitle(title.map { "\($0) practice" } ?? "Practice")
        .navigationBarTitleDisplayMode(ids == nil ? .large : .inline)
    }

    private func problems(_ include: (Problem) -> Bool) -> [Problem] {
        store.problems.filter { include($0) && (source == "all" || $0.source == source) }
    }

    private func rows(_ list: [Problem]) -> some View {
        ForEach(list) { p in
            NavigationLink {
                WebScreen(title: "Problem", route: "practice&id=\(p.id)")
            } label: {
                ProblemRow(problem: p)
            }
        }
    }
}

struct ProblemRow: View {
    let problem: Problem

    var body: some View {
        VStack(alignment: .leading, spacing: 3) {
            Text(problem.titleText)
            HStack(spacing: 6) {
                Text(problem.isCourse ? "Course" : "New")
                    .foregroundStyle(problem.isCourse ? Color.secondary : Color.accentColor)
                Text(String(repeating: "●", count: problem.difficulty) + String(repeating: "○", count: max(0, 3 - problem.difficulty)))
                    .foregroundStyle(.secondary)
                    .accessibilityLabel("Difficulty \(problem.difficulty) of 3")
            }
            .font(.caption)
        }
    }
}
