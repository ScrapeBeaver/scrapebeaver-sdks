

# ValidationErrorLocInner

## anyOf schemas
* [Integer](Integer.md)
* [String](String.md)

## Example
```java
// Import classes:
import com.scrapebeaver.model.ValidationErrorLocInner;
import com.scrapebeaver.model.Integer;
import com.scrapebeaver.model.String;

public class Example {
    public static void main(String[] args) {
        ValidationErrorLocInner exampleValidationErrorLocInner = new ValidationErrorLocInner();

        // create a new Integer
        Integer exampleInteger = new Integer();
        // set ValidationErrorLocInner to Integer
        exampleValidationErrorLocInner.setActualInstance(exampleInteger);
        // to get back the Integer set earlier
        Integer testInteger = (Integer) exampleValidationErrorLocInner.getActualInstance();

        // create a new String
        String exampleString = new String();
        // set ValidationErrorLocInner to String
        exampleValidationErrorLocInner.setActualInstance(exampleString);
        // to get back the String set earlier
        String testString = (String) exampleValidationErrorLocInner.getActualInstance();
    }
}
```


