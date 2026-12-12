"""Keep GroupBy.apply behavior stable on pandas 3.

pandas 3 excludes grouping columns from the frame passed to ``GroupBy.apply``
and rejects ``include_groups=True``. Measures and preprocessing still expect
those columns (for example ``uid``) to be present, which was the default
through pandas 2.2.
"""

from pandas.core.groupby.generic import DataFrameGroupBy

_groupby_apply = DataFrameGroupBy.apply


def _restore_group_columns(subset, group_names, original_columns):
    key = subset.name
    if len(group_names) == 1:
        keys = (key,)
    else:
        keys = key

    restored = subset.copy()
    for name, value in zip(group_names, keys):
        restored[name] = value

    ordered = [column for column in original_columns if column in restored.columns]
    extra = [column for column in restored.columns if column not in ordered]
    return restored[ordered + extra]


def _apply_including_groups(self, func, *args, **kwargs):
    keys = self.keys
    if isinstance(keys, str):
        group_names = [keys]
    else:
        group_names = [name for name in keys if name is not None]
    if not group_names:
        return _groupby_apply(self, func, *args, **kwargs)

    original_columns = list(self.obj.columns)

    def wrapped(subset, *inner_args, **inner_kwargs):
        restored = _restore_group_columns(subset, group_names, original_columns)
        return func(restored, *inner_args, **inner_kwargs)

    return _groupby_apply(self, wrapped, *args, **kwargs)


DataFrameGroupBy.apply = _apply_including_groups
