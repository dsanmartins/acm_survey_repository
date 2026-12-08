# Exact recorded search strings

The eight blocks reproduce the byte-preserved files in `search_strings/` (trailing whitespace omitted only in display). Files and historical hashes are the exact authority.

## Scopus S1

Source: `search_strings/scopus_s1.txt`.

```text
TITLE-ABS-KEY(
  ("quantum software"
   OR "quantum program*"
   OR "quantum programming")
  AND
  ("software bug*"
   OR "program bug*"
   OR "bug pattern*"
   OR "software fault*"
   OR "program fault*"
   OR "software defect*"
   OR "fault model*"
   OR "bug taxonomy"
   OR "bug classification"
   OR "fault classification"
   OR "static analysis"
   OR "software testing"
   OR "program testing"
   OR "mutation testing"
   OR "software validation"
   OR "program validation")
)
```

## Scopus S2

Source: `search_strings/scopus_s2.txt`.

```text
TITLE-ABS-KEY(
  ("quantum software"
   OR "quantum program*"
   OR "quantum programming"
   OR "quantum circuit*")
  AND
  ("model-driven"
   OR "model driven"
   OR "model-driven engineering"
   OR "model driven engineering"
   OR metamodel*
   OR "meta-model*"
   OR "domain-specific model*"
   OR "domain specific model*"
   OR "domain-specific language*"
   OR "domain specific language*"
   OR "software model*"
   OR UML)
)
```

## Scopus S3

Source: `search_strings/scopus_s3.txt`.

```text
TITLE-ABS-KEY(
  ("quantum software"
   OR "quantum program*"
   OR "quantum programming"
   OR "quantum circuit*")
  AND
  (constraint*
   OR invariant*
   OR "well-formedness"
   OR "well formedness"
   OR "model validation"
   OR "structural validation")
  AND
  ("software engineering"
   OR "software model*"
   OR metamodel*
   OR "meta-model*"
   OR "model-driven"
   OR "model driven"
   OR "domain-specific language*"
   OR "domain specific language*"
   OR UML
   OR "static analysis")
)
```

## Scopus S4

Source: `search_strings/scopus_s4.txt`.

```text
TITLE-ABS-KEY(
  ("quantum software"
   OR "quantum program*"
   OR "quantum programming"
   OR "quantum circuit*")
  AND
  ("bug-fix pattern*"
   OR "bug fix pattern*"
   OR "code smell*"
   OR "software smell*"
   OR "feature model*"
   OR "variability model*"
   OR "modeling strateg*"
   OR "modelling strateg*"
   OR "model constraint*"
   OR "model-level constraint*"
   OR "model level constraint*"
   OR "structural constraint*"
   OR "configuration constraint*")
)
```

## Web of Science S1

Source: `search_strings/wos_s1.txt`.

```text
TS=(
  ("quantum software"
   OR "quantum program*"
   OR "quantum programming")
  AND
  ("software bug*"
   OR "program bug*"
   OR "bug pattern*"
   OR "software fault*"
   OR "program fault*"
   OR "software defect*"
   OR "fault model*"
   OR "bug taxonomy"
   OR "bug classification"
   OR "fault classification"
   OR "static analysis"
   OR "software testing"
   OR "program testing"
   OR "mutation testing"
   OR "software validation"
   OR "program validation")
)
```

## Web of Science S2

Source: `search_strings/wos_s2.txt`.

```text
TS=(
  ("quantum software"
   OR "quantum program*"
   OR "quantum programming"
   OR "quantum circuit*")
  AND
  ("model-driven"
   OR "model driven"
   OR "model-driven engineering"
   OR "model driven engineering"
   OR metamodel*
   OR "meta-model*"
   OR "domain-specific model*"
   OR "domain specific model*"
   OR "domain-specific language*"
   OR "domain specific language*"
   OR "software model*"
   OR UML)
)
```

## Web of Science S3

Source: `search_strings/wos_s3.txt`.

```text
TS=(
  ("quantum software"
   OR "quantum program*"
   OR "quantum programming"
   OR "quantum circuit*")
  AND
  (constraint*
   OR invariant*
   OR "well-formedness"
   OR "well formedness"
   OR "model validation"
   OR "structural validation")
  AND
  ("software engineering"
   OR "software model*"
   OR metamodel*
   OR "meta-model*"
   OR "model-driven"
   OR "model driven"
   OR "domain-specific language*"
   OR "domain specific language*"
   OR UML
   OR "static analysis")
)
```

## Web of Science S4

Source: `search_strings/wos_s4.txt`.

```text
TS=(
  ("quantum software"
   OR "quantum program*"
   OR "quantum programming"
   OR "quantum circuit*")
  AND
  ("bug-fix pattern*"
   OR "bug fix pattern*"
   OR "code smell*"
   OR "software smell*"
   OR "feature model*"
   OR "variability model*"
   OR "modeling strateg*"
   OR "modelling strateg*"
   OR "model constraint*"
   OR "model-level constraint*"
   OR "model level constraint*"
   OR "structural constraint*"
   OR "configuration constraint*")
)
```

