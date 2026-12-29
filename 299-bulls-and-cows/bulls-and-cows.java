class Solution {
    public String getHint(String s, String g) {
        int n=s.length();

        int a=0;
        int b=0;

        int[] arr1=new int[10];
        int[] arr2=new int[10];

        for(int i=0;i<n;i++){

            if(s.charAt(i)==g.charAt(i)){
                a++;
            }
            else{
                arr1[s.charAt(i)-'0']++;
                arr2[g.charAt(i)-'0']++;
            }
        }

        for(int i=0;i<10;i++){
            b+=Math.min(arr1[i],arr2[i]);
        }

        return a+"A"+b+"B";
    }
}