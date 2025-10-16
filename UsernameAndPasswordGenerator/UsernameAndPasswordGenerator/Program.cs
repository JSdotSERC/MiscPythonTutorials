using System.Collections.Generic;
using System.Numerics;

namespace UsernameAndPasswordGenerator
{
    public class Program
    {
        private static String? firstName, lastName;
        private static String? userName = "";
        private static String? password = "";

        public static void Main(string[] args)
        {
            Console.WriteLine("*******************************");
            Console.WriteLine("USERNAME AND PASSWORD GENERATOR");
            Console.WriteLine("*******************************");
            Console.Write("Please enter your first and last name, separated by a space: ");
            String? input = Console.ReadLine()!.Trim();
            firstName = input!.Split(" ")[0];
            lastName = input.Split(" ")[1];
            Console.WriteLine($"\nWelcome {firstName} {lastName}!\n");
            Console.WriteLine("**********************************************************");
            Console.WriteLine("\t\tUSERNAME SELECTION");
            Console.WriteLine("**********************************************************");
            GetUsername();
            Console.WriteLine("**********************************************************");
            Console.WriteLine("\t\tPASSWORD SELECTION");
            Console.WriteLine("**********************************************************");
            GetPassword();
            Console.WriteLine($"\n{firstName}, your username is {userName} and your password is {password}.");
        }

        private static void PrintUsernameRules()
        {
            // Printing of username rules
            Console.WriteLine("Username must conform to the following rules:\n");
            Console.WriteLine("1.MUST be a MINIMUM of 5 characters");
            Console.WriteLine("2.MUST contain AT LEAST ONE number");
            Console.WriteLine("3.MUST be lowercase");
            Console.WriteLine("4.MUST NOT contain spaces, or non-alphanumeric characters");
            Console.WriteLine("5.MUST NOT contain your complete first name or last name");
        }

        private static void PrintPasswordRules()
        {
            // Printing of password rules
            Console.WriteLine("Password must conform to the following rules:\n");
            Console.WriteLine("1.MUST be a MINIMUM of 8 characters and a MAXIMUM of 15");
            Console.WriteLine("2.MUST contain AT LEAST ONE number");
            Console.WriteLine("3.MUST be a mixture of UPPERCASE and lowercase characters");
            Console.WriteLine("4.MUST contain AT LEAST ONE non-alphanumeric character");
            Console.WriteLine("5.MUST NOT contain spaces");
            Console.WriteLine("6.MUST NOT contain your complete first name or last name");
        }

        private static void GetUsername()
        {
            while (!UserNameIsValid(userName!))
            {
                PrintUsernameRules();
                Console.Write($"\nPlease choose a suitable username {firstName}: ");
                userName = Console.ReadLine();
                if (!UserNameIsValid(userName!))
                {
                    Console.WriteLine($"That is an invalid username {firstName}.\n");
                }
                else
                {
                    Console.WriteLine($"Username accepted {firstName}.\n");
                }
            }
        }

        private static void GetPassword()
        {
            while (!PasswordIsValid(password!))
            {
                PrintPasswordRules();
                Console.Write($"\nPlease choose a suitable password {firstName}: ");
                password = Console.ReadLine();
                if (!PasswordIsValid(password!))
                {
                    Console.WriteLine($"That is an invalid password {firstName}.\n");
                }
                else
                {
                    Console.WriteLine($"Password accepted {firstName}.\n");
                }
            }
        }

        private static bool UserNameIsValid(String input)
        {
            // Check minimum of 5 characters, at least one number,
            // no uppercase characters, no spaces, no special
            // characters and no full first or last names

            return ((input.Length >= 5) &&
                        input.Any(Char.IsDigit) &&
                        !input.Any(Char.IsUpper) &&
                        !input.Any(Char.IsWhiteSpace) &&
                        !HasSpecialChars(input) &&
                        !ContainsFullNames(input));
        }

        private static bool PasswordIsValid(String input)
        {
            // Check between 8 and 15 characters, at least one number,
            // both uppercase and lowercase characters, no spaces,
            // special characters and no full first or last names

            return ((PasswordLengthIsValid(input) &&
                        input.Any(Char.IsDigit) &&
                        input.Any(Char.IsUpper) &&
                        input.Any(Char.IsLower) &&
                        !input.Any(Char.IsWhiteSpace) &&
                        HasSpecialChars(input) &&
                        !ContainsFullNames(input)));
        }

        private static bool HasSpecialChars(String input)
        {
            // Character array listing
            // possible special characters
            // NOTE - this is not a complete
            // list as it DOESN'T include
            // foreign language characters!
            char[] characters =
            {
                '`', '¬', '¦', '!','"','£','$',
                '%','^','&','*','(',')','-','_',
                '+','=','{','}','[',']',':',';',
                '@','\'','~','#','|','\\','<','>',
                ',','.','?','/'
            };

            // Iteration of the character
            // array using a foreach
            foreach (char c in characters)
            {
                // Checking to see if input
                // string contains any of the
                // special characters
                if (input.Contains(c))
                {
                    // True if input string contains
                    // special characters
                    return true;
                }
            }
            // False if no special characters
            // contained in the input string
            return false;
        }

        private static bool PasswordLengthIsValid(String input)
        {
            // Return true if length between 8 and 15 characters
            return (input.Length >= 8 && input.Length <= 15);
        }

        private static bool ContainsFullNames(String input)
        {
            // Input must not contain full first or last names
            return (input.ToLower().Contains(firstName!.ToLower()) || 
                input.ToLower().Contains(lastName!.ToLower()));
        }
    }
}