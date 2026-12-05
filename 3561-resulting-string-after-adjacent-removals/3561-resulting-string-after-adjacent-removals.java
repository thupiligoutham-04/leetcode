class Solution {
    public String resultingString(String s) {
        StringBuilder sb = new StringBuilder();
        for (char ch : s.toCharArray()) {
            if (sb.length() != 0) {
                int d = Math.abs(ch - sb.charAt(sb.length() - 1));
                if (d == 1 || d == 25) {
                    sb.deleteCharAt(sb.length() - 1);
                } else {
                    sb.append(ch);
                }
            } else {
                sb.append(ch);
            }
        }
        return sb.toString();
    }
}