import java.util.Set;
import java.util.function.Function;

public class PolicyGateway {
    record Request(String tenant, String tool, String resource) {}
    record Result(String status, String value) {}
    static Result execute(Request r, String tenant, Set<String> resources, Function<String,String> reader) {
        if (!tenant.equals(r.tenant()) || !resources.contains(r.resource()))
            return new Result("denied", "");
        if ("update".equals(r.tool())) return new Result("review", "");
        if (!"read".equals(r.tool())) return new Result("denied", "");
        try { return new Result("ok", reader.apply(r.resource())); }
        catch (RuntimeException e) { return new Result("failed", ""); }
    }
    static void check(boolean condition) {
        if (!condition) throw new AssertionError("policy test failed");
    }
    public static void main(String[] args) {
        var scope = Set.of("ticket-1");
        Function<String,String> reader = id -> "open";
        check(execute(new Request("a","read","ticket-1"),"a",scope,reader).status().equals("ok"));
        check(execute(new Request("b","read","ticket-1"),"a",scope,reader).status().equals("denied"));
        check(execute(new Request("a","read","ticket-2"),"a",scope,reader).status().equals("denied"));
        check(execute(new Request("a","update","ticket-1"),"a",scope,reader).status().equals("review"));
        check(execute(new Request("a","delete","ticket-1"),"a",scope,reader).status().equals("denied"));
        check(execute(new Request("a","read","ticket-1"),"a",scope,id -> {throw new RuntimeException();}).status().equals("failed"));
        System.out.println("6 policy checks passed");
    }
}
