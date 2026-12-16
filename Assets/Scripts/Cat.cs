using UnityEngine;

// Shelter Cat (Week 7 studio): wander, watch, flee.
// Based on the slide 25 starter code. Pick a personality card in the Inspector:
// it fills in the starting numbers, then you can tune them freely.
public class Cat : MonoBehaviour
{
    public enum Card { Curious, Shy, Lazy, Restless }
    public enum Mood { Wander, Watch, Flee }

    [Header("Personality card (keep it secret!)")]
    [SerializeField] Card card = Card.Curious;

    [Header("Numbers (tune until it feels right)")]
    [SerializeField] Transform player;
    [SerializeField] float speed = 1.5f, noticeDist = 6f, fleeDist = 1f;
    [SerializeField] float minWait = 1f, maxWait = 3f;

    // Remembers which card's numbers are loaded, so tuning a number doesn't reset it.
    [SerializeField, HideInInspector] Card loadedCard = Card.Curious;

    public Mood CurrentMood { get; private set; } = Mood.Wander;

    Vector3 target;
    float waitTimer;

    void Start()
    {
        target = transform.position;
    }

    void Update()
    {
        if (player == null) return;

        Vector3 away = transform.position - player.position;
        away.y = 0;
        float d = away.magnitude;

        if (d < fleeDist)                                            // FLEE
        {
            CurrentMood = Mood.Flee;
            target = transform.position + away;
        }
        else if (d < noticeDist)                                     // WATCH
        {
            CurrentMood = Mood.Watch;
            target = transform.position;
            transform.forward = -away;
        }
        else                                                         // WANDER
        {
            CurrentMood = Mood.Wander;
            if ((waitTimer -= Time.deltaTime) <= 0)
            {
                target = transform.position + new Vector3(Random.Range(-4f, 4f), 0, Random.Range(-4f, 4f));
                waitTimer = Random.Range(minWait, maxWait);
            }
        }

        // Stay on the floor (a Plane scaled to 2 is 20 x 20).
        target.x = Mathf.Clamp(target.x, -9f, 9f);
        target.z = Mathf.Clamp(target.z, -9f, 9f);

        // Face where it walks (except when watching, then it faces you).
        Vector3 step = target - transform.position;
        step.y = 0;
        if (CurrentMood != Mood.Watch && step.sqrMagnitude > 0.01f)
            transform.forward = step;

        transform.position = Vector3.MoveTowards(transform.position, target, speed * Time.deltaTime);
    }

    // Runs in the editor when a value changes in the Inspector.
    void OnValidate()
    {
        if (card == loadedCard) return;
        loadedCard = card;
        switch (card)
        {
            case Card.Curious:  speed = 1.5f; noticeDist = 6f; fleeDist = 1f; minWait = 1f;   maxWait = 3f; break;
            case Card.Shy:      speed = 3f;   noticeDist = 6f; fleeDist = 4f; minWait = 2f;   maxWait = 4f; break;
            case Card.Lazy:     speed = 0.8f; noticeDist = 2f; fleeDist = 1f; minWait = 4f;   maxWait = 8f; break;
            case Card.Restless: speed = 4f;   noticeDist = 3f; fleeDist = 2f; minWait = 0.3f; maxWait = 1f; break;
        }
    }
}
