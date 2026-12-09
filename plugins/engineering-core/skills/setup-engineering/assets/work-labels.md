# Work labels

Record how work is classified as labels, so the tracker can filter it. Keep the work body for what a label or native relationship cannot hold. Map each group to existing labels or issue types where the repository has them. The defaults are suitable when adopting new names.

| Group | Default labels | Rule |
| --- | --- | --- |
| Level | `level:epic`, `level:feature`, `level:story`, `level:task`, `level:decision` | One on every work item and decision record. Also set a native issue type with the same name when the project has one. |
| Nature | `nature:defect`, `nature:enhancement`, `nature:migration`, `nature:refactoring`, `nature:integration`, `nature:verification` | One category label on every work item. It is a nature label, or a repository category that takes its place in the triage category mapping. Replaces the triage `bug` and `enhancement` categories. |
| Area | `area:<domain>` | One for each affected domain or technical package, named from the discovered domain layout. |
| Lane | `lane:<resource>` | One for each shared resource the item changes, such as `lane:schema` for migration numbering. Only one open item uses a lane at a time unless its protocol says otherwise. |

Give each group one colour so a list reads at a glance. In GitLab use scoped labels, such as `level::task`. GitLab then keeps one label in each single-value group.

**Level** <label or native type for each level>
**Native types** <issue types mapped to levels, or none>
**Nature** <label for each nature, and any existing label it replaces>
**Areas** <label for each domain or package>
**Lanes** <label and resource, with the record that states its claim, release and sequencing protocol>
**Label changes** <who may create, rename or retire labels>

After the remote write is authorised, create the missing labels. With `--force`, the command also updates a label that already exists:

```sh
gh label create "level:task" --color 1d76db --description "Independently actionable change or check" --force -R <owner/repo>
```

Relabel existing items only with an agreed plan. List the items affected and the labels added or removed before writing.
