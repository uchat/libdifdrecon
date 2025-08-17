# libdifdrecon

A small utility that takes output from libdiff and filter out diff blocks that only
white-spaces were changed.

This is originally used for finding meaningful diff blocks to send to the LLM as part of incident analysis.

### Example Output
```
libdiff result (white spaces are not ignored)
============================================================
--- 
+++ 
@@ -15,14 +15,14 @@
             for (int j = 0; j < n - i - 1; j++)
             {
                 // Compare adjacent elements
-                if (arr[j] > arr[j + 1])
-                {
-                    // Swap elements if they are in the wrong order
-                    int temp = arr[j];
-                    arr[j] = arr[j + 1];
-                    arr[j + 1] = temp;
-                }
-            }
+                if (arr[j] <= arr[j + 1])
+                    continue;
+
+                // Swap elements if they are in the wrong order
+                int temp = arr[j];
+                arr[j] = arr[j + 1];
+                arr[j + 1] = temp;
+        }
         }
     }



result from ignoring white spaces and reconstruct the diff
============================================================
@@ -15,13 +15,13 @@
             for (int j = 0; j < n - i - 1; j++)
             {
                 // Compare adjacent elements
-                if (arr[j] > arr[j + 1])
-                {
+                if (arr[j] <= arr[j + 1])
+                    continue;
+
                 // Swap elements if they are in the wrong order
                 int temp = arr[j];
                 arr[j] = arr[j + 1];
                 arr[j + 1] = temp;
-                }
             }
         }
     }


```


## Features

- Compare text files and generate unified diffs
- Filter out changes that are purely whitespace-related
- Preserve meaningful content changes
- Zero external dependencies (uses only Python standard library)

## Installation

### From Git Repository (Recommended)
```bash
pip install git+https://github.com/uchat/libdifdrecon.git
```

### Local Development Install
```bash
git clone https://github.com/uchat/libdifdrecon.git
cd libdifdrecon
pip install -e .
```

## Usage

### Python API
```python
from libdifdrecon import diff_ignore_whitespace, diff_files_ignore_whitespace

# Compare strings
old_content = "SELECT * FROM table WHERE id = 1"
new_content = "SELECT   *   FROM   table   WHERE   id   =   1"  # More spaces
diff_lines = diff_ignore_whitespace(old_content, new_content)
print(len(diff_lines))  # 0 - no meaningful changes

# Compare files
diff_lines = diff_files_ignore_whitespace("old.sql", "new.sql")
for line in diff_lines:
    print(line)
```



## License

MIT License - see [LICENSE](LICENSE) file for details.